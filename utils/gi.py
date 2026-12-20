"""Shared helpers for reading gameinfo.gi, docs/CHANGES.txt and Valve's convar dump.

Standard library only, so every script runs with a plain Python 3.9+ on Windows or Linux.
"""

from __future__ import annotations

import re
import sys
import urllib.request
from dataclasses import dataclass, field
from decimal import Decimal, DecimalException, localcontext
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
GI = REPO / "experimental-config" / "gameinfo.gi"
ACTIVE_CONFIGS = {"stable": REPO / "stable-config" / "gameinfo.gi", "experimental": GI}
CHANGES = REPO / "docs" / "CHANGES.txt"
CACHE = Path(__file__).resolve().parent / ".cache"

# Sections named by the historical matchmaking warning; drift is diagnostic, not a current runtime test.
GUARDED = ("Engine2", "MaterialSystem2", "NetworkSystem", "Particles", "RenderSystem", "SceneSystem", "WorldRenderer")

# An upstream banner can precede more custom assignments. Find the actual stock tail structurally.
END_OF_CONFIG = "END OF CONFIG"

VALVE_RAW = "https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/{ref}/{path}"
VALVE_CONVARS = "DumpSource2/convars.txt"
VALVE_GI = "game/citadel/gameinfo.gi"
UPSTREAM_RAW = "https://raw.githubusercontent.com/Sqooky/OptimizationLock/{ref}/Sqooky%27s%20.gi/gameinfo.gi"


# --------------------------------------------------------------------------------------------------------------------
# Generic KeyValues parsing (enough for gameinfo.gi: quoted/unquoted tokens, braces, // comments, no #base/conditionals)
# --------------------------------------------------------------------------------------------------------------------

@dataclass
class KV:
    key: str
    value: str | None  # None for a section
    line: int  # 1-based line of the key
    children: list["KV"] = field(default_factory=list)
    open_line: int = 0
    end_line: int = 0

    def section(self, name: str) -> "KV | None":
        for c in self.children:
            if c.value is None and c.key == name:
                return c
        return None


def tokenize(text: str):
    """Yield (token, line, quoted). Comments are dropped."""
    text = text.removeprefix("\ufeff")
    if "\0" in text:
        raise ValueError("NUL character in KeyValues input")
    i, n, line = 0, len(text), 1
    while i < n:
        ch = text[i]
        if ch == "\n":
            line += 1
            i += 1
        elif ch.isspace():
            i += 1
        elif text.startswith("//", i):
            j = text.find("\n", i)
            i = n if j < 0 else j
        elif ch in "{}":
            yield ch, line, False
            i += 1
        elif ch == '"':
            j = text.find('"', i + 1)
            if j < 0 or "\n" in text[i + 1:j]:
                raise ValueError(f"line {line}: unterminated quote")
            if j > i + 1 and text[j - 1] == "\\":
                raise ValueError(f"line {line}: escaped quotes are unsupported")
            tok = text[i + 1:j]
            yield tok, line, True
            i = j + 1
        else:
            j = i
            while j < n and not text[j].isspace() and text[j] not in '{}"' and not text.startswith("//", j):
                j += 1
            tok = text[i:j]
            if tok.startswith(("#", "[")):
                raise ValueError(f"line {line}: unsupported directive or conditional {tok!r}")
            yield tok, line, False
            i = j


def parse_kv(text: str) -> KV:
    """Parse KeyValues text into a root KV whose children are the top-level entries."""
    root = KV("<root>", None, 0)
    stack = [root]
    pending: tuple[str, int] | None = None
    for tok, line, quoted in tokenize(text):
        if tok == "{" and not quoted:
            if pending is None:
                raise ValueError(f"line {line}: '{{' without a key")
            node = KV(pending[0], None, pending[1], open_line=line)
            stack[-1].children.append(node)
            stack.append(node)
            pending = None
        elif tok == "}" and not quoted:
            if pending is not None:
                raise ValueError(f"line {pending[1]}: key {pending[0]!r} has no value")
            if len(stack) == 1:
                raise ValueError(f"line {line}: unmatched '}}'")
            stack.pop().end_line = line
        elif pending is None:
            if not tok:
                raise ValueError(f"line {line}: empty key")
            pending = (tok, line)
        else:
            stack[-1].children.append(KV(pending[0], tok, pending[1]))
            pending = None
    if pending is not None:
        raise ValueError(f"line {pending[1]}: key {pending[0]!r} has no value")
    if len(stack) != 1:
        raise ValueError(f"unclosed section {stack[-1].key!r} opened on line {stack[-1].line}")
    return root


def gameinfo_root(text: str) -> KV:
    root = parse_kv(text)
    gi = root.section("GameInfo")
    if gi is None or len(root.children) != 1:
        raise ValueError("expected a single GameInfo section and no other root entries")
    if gi.section("ConVars") is None or sum(c.key.casefold() == "convars" for c in gi.children) != 1:
        raise ValueError("expected a single GameInfo/ConVars section")
    return gi


def flatten(node: KV, prefix: tuple[str, ...] = ()) -> list[tuple[tuple[str, ...], str, int]]:
    """List of (path, value, line) for every scalar under node, in file order."""
    out = []
    for c in node.children:
        if c.value is None:
            out.extend(flatten(c, prefix + (c.key,)))
        else:
            out.append((prefix + (c.key,), c.value, c.line))
    return out


# --------------------------------------------------------------------------------------------------------------------
# Line-level view of the ConVars block (sees commented-out settings too)
# --------------------------------------------------------------------------------------------------------------------

_KEY = r'(?:"[A-Za-z_][\w.]*"|[A-Za-z_][\w.]*)'
_NUMBER = r'[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?'
_BARE = rf'(?:{_NUMBER}|(?i:true|false))'
SETTING_RE = re.compile(rf'^\s*(?://\s*)?{_KEY}\s+(?:"[^"]*"|{_BARE})\s*(?://(?P<note>.*))?$')
DISABLED = re.compile(rf'^\s*//\s*({_KEY})\s+(?:"([^"]*)"|({_BARE}))\s*(?://.*)?$')
# Default tags: the bracketed `[def: X]` (also `[default: X]`) and OptimizationLock 4.0's leading `default: X |` column.
DEF_RE = re.compile(r'\[def(?:ault)?:\s*(?P<def>[^\]]*)\]|^\s*default:\s*(?P<col>"[^"]*"|[^\s|]+)')


@dataclass
class Setting:
    line: int  # 1-based
    name: str
    value: str
    active: bool
    note: str  # trailing // comment text, without the leading //
    region: str  # "tweak", "svdoc" or "tail"

    @property
    def def_tag(self) -> str | None:
        m = DEF_RE.search(self.note)
        return (m.group("def") if m.group("def") is not None else m.group("col")).strip() if m else None


def convars_bounds(lines: list[str]) -> tuple[int, int]:
    """0-based key and closing-brace lines of GameInfo/ConVars (quoted keys accepted)."""
    text = "\n".join(lines)
    section = gameinfo_root(text).section("ConVars")
    return section.line - 1, section.end_line - 1


def disabled_entries(root: KV, lines: list[str]):
    """Yield (path, value, line) for whole-line disabled candidates, in their actual enclosing section."""
    for n in range(root.open_line + 1, root.end_line):
        match = DISABLED.match(lines[n - 1])
        if not match:
            continue
        name, quoted, bare = match.groups()
        node, path = root, ()
        while True:
            child = next((c for c in node.children if c.open_line < n < c.end_line), None)
            if child is None:
                break
            node = child
            path += (node.key,)
        yield path + (name.strip('"'),), quoted if quoted is not None else bare, n


def ordered_entries(nodes: list[KV], disabled=()) -> list[str]:
    """Comparable declarations including section boundaries, repeated keys and optional disabled entries."""
    rows = []

    def visit(children, prefix):
        for node in children:
            path = prefix + node.key
            if node.value is None:
                rows.append((node.line, path + " {"))
                visit(node.children, path + "/")
                rows.append((node.end_line, "} " + path))
            else:
                rows.append((node.line, f"{path} = {node.value!r}"))

    visit(nodes, "")
    rows.extend((n, f"// {'/'.join(p)} = {v!r}") for p, v, n in disabled)
    # Stable sort preserves parse order within inline blocks.
    return [entry for _, entry in sorted(rows, key=lambda row: row[0])]


def declarations(text: str) -> list[str]:
    root = gameinfo_root(text)
    return ordered_entries(root.children, disabled_entries(root, text.splitlines()))


def stock_tail_index(section: KV) -> int:
    """Position of the inherited rate metadata, or the end when the marker is absent."""
    return next((i for i, c in enumerate(section.children) if c.key == "rate" and c.value is None
                 and {x.key for x in c.children} >= {"min", "default", "max"}), len(section.children))


def stock_tail_line(section: KV, fallback: int) -> int:
    index = stock_tail_index(section)
    return section.children[index].line if index < len(section.children) else fallback


def settings(lines: list[str]) -> list[Setting]:
    """Direct ConVars assignments, including disabled quoted, numeric and boolean lines, in file order.

    Nested rate bounds and version/default blocks are metadata, not ConVar names.
    Duplicate assignments remain separate; this parser makes no precedence claim.
    The stock-tail boundary is the inherited rate range block, not END OF CONFIG:
    some revisions have had custom assignments between the comment and the tail.
    """
    text = "\n".join(lines)
    section = gameinfo_root(text).section("ConVars")
    direct: dict[int, list[tuple[KV, bool]]] = {}
    tail = stock_tail_index(section)
    for index, child in enumerate(section.children):
        if child.value is not None:
            direct.setdefault(child.line, []).append((child, index >= tail))
    tail_line = section.children[tail].line if tail < len(section.children) else len(lines) + 1
    disabled = {n: (p[0], v) for p, v, n in disabled_entries(section, lines) if len(p) == 1}
    region, out = "tweak", []
    for line in range(section.open_line, section.end_line + 1):
        raw = lines[line - 1]
        if END_OF_CONFIG in raw:
            region = "svdoc"
        if line > tail_line:
            region = "tail"
        elif line in direct and region == "svdoc":
            region = "tweak"
        m = SETTING_RE.match(raw)
        nodes = direct.get(line, [])
        note = m.group("note").strip() if m and m.group("note") else ""
        for node, inherited in nodes:
            out.append(Setting(line, node.key, node.value, True, note, "tail" if inherited else region))
        if line in disabled:
            name, value = disabled[line]
            out.append(Setting(line, name, value, False, note, region))
    return out


def config_paths(choice: str) -> list[Path]:
    """Resolve the shared CLI selector without accepting ambiguous arbitrary filenames."""
    return list(ACTIVE_CONFIGS.values()) if choice == "both" else [ACTIVE_CONFIGS[choice]]


def add_config_argument(parser, default: str = "both") -> None:
    parser.add_argument("--config", choices=("stable", "experimental", "both"), default=default,
                        help=f"active config(s) to inspect (default {default})")


def nonempty(value: str) -> str:
    """An empty shell variable must never turn local evidence into a remote fetch."""
    if not value.strip():
        raise ValueError("expected a nonempty argument")
    return value


def run_cli(main) -> None:
    """Reserve exit status 2 for invalid inputs, distinct from audit findings."""
    try:
        sys.exit(main())
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        sys.exit(2)


# --------------------------------------------------------------------------------------------------------------------
# Valve's convar dump (DumpSource2/convars.txt)
# --------------------------------------------------------------------------------------------------------------------

HEADER_RE = re.compile(r'^(?P<name>[\w.+-]+)(?: (?P<default>"[^"]*"|\[[^\]]+\]|[^\s"\[\]]+))? \((?P<meta>[^()]*)\)$')


@dataclass
class ConVar:
    name: str
    default: str
    flags: set[str]
    min: str | None
    max: str | None
    description: str
    enum: str | None = None


def parse_dump(text: str, *, commands: bool = False, require_help: bool = False) -> dict[str, ConVar]:
    """Reject malformed records instead of silently dropping them. Real captures have a help line per header."""
    out: dict[str, ConVar] = {}
    cur: ConVar | None = None
    lines = text.removeprefix("\ufeff").splitlines()
    for n, raw in enumerate(lines, 1):
        if raw.startswith("\t"):
            if cur is None:
                raise ValueError(f"dump line {n}: help without a header")
            if raw.strip() != "<no description>":
                cur.description = (cur.description + " " + raw.strip()).strip()
            continue
        if not raw.strip():
            cur = None
            continue
        m = HEADER_RE.match(raw)
        if not m or (m.group("default") is None) != commands:
            kind = "command" if commands else "ConVar"
            raise ValueError(f"dump line {n}: invalid {kind} header {raw!r}")
        name = m.group("name")
        if name in out:
            raise ValueError(f"dump line {n}: duplicate registration for {name}")
        if require_help and (n == len(lines) or not lines[n].startswith("\t") or not lines[n].strip()):
            raise ValueError(f"dump line {n}: missing help for {name}, possibly truncated")
        bounds = {}
        enum = None
        flags: set[str] = set()
        for part in m.group("meta").split(","):
            part = part.strip()
            if part.startswith(("min:", "max:")):
                key, value = part[:3], part[4:].strip()
                if key in bounds or not re.fullmatch(_NUMBER, value) or scalar_number(value) is None:
                    raise ValueError(f"dump line {n}: invalid or duplicate {key} bound")
                bounds[key] = value
            elif part.startswith("enum:"):
                if enum or not re.fullmatch(r"[A-Za-z_]\w*", part[5:].strip()):
                    raise ValueError(f"dump line {n}: invalid or duplicate enum for {name}")
                enum = part[5:].strip()
            else:
                for flag in part.split():
                    if not re.fullmatch(r"[A-Za-z_]\w*", flag) or flag in {"min", "max", "enum"}:
                        raise ValueError(f"dump line {n}: invalid flag or malformed metadata {flag!r}")
                    flags.add(flag)
        lo, hi = bounds.get("min"), bounds.get("max")
        if lo is not None and hi is not None and Decimal(lo) > Decimal(hi):
            raise ValueError(f"dump line {n}: reversed bounds for {name}")
        cur = ConVar(name, m.group("default") or "", flags, lo, hi, "", enum)
        out[name] = cur
    if not out:
        raise ValueError("empty registration dump")
    return out


def normalize(value: str) -> str:
    """Compare-friendly form: true/false/1/0 unified, numbers canonical, vectors as space-separated."""
    v = value.strip()
    if len(v) >= 2 and v[0] in "'\"" and v[-1] == v[0]:
        v = v[1:-1]
    if v.lower() in ("true", "false"):
        return "1" if v.lower() == "true" else "0"
    vector = v[1:-1].strip() if v.startswith("[") and v.endswith("]") else v
    parts = re.split(r"\s*,\s*|\s+", vector)
    if vector != v and len(parts) == 1:
        return v  # A bracketed value isn't a scalar, even with one component.
    if not all(re.fullmatch(_NUMBER, part) for part in parts):
        return v  # Never strip arbitrary punctuation or reinterpret free text.
    try:
        # Preserve significant digits even beyond binary floating point precision.
        with localcontext() as context:
            context.prec = max(map(len, parts))
            return " ".join(str(Decimal(part).normalize() or 0) for part in parts)
    except DecimalException:
        return v


def scalar_number(value: str) -> Decimal | None:
    """A bounded scalar request must represent one finite number or a boolean."""
    value = normalize(value)
    if not re.fullmatch(_NUMBER, value):
        return None
    try:
        return Decimal(value)
    except DecimalException:
        return None


# --------------------------------------------------------------------------------------------------------------------
# Fetching with a small on-disk cache (utils/.cache, gitignored)
# --------------------------------------------------------------------------------------------------------------------

def cache_ref(ref: str) -> str:
    """Refs can contain slashes; keep cache filenames inside the cache directory."""
    from urllib.parse import quote
    return quote(ref, safe="")


def fetch(url: str, cache_name: str, refresh: bool = False) -> str:
    CACHE.mkdir(exist_ok=True)
    path = CACHE / cache_name
    if path.exists() and not refresh:
        return path.read_text(encoding="utf-8")
    try:
        with urllib.request.urlopen(url, timeout=60) as r:
            text = r.read().decode("utf-8")
    except OSError as e:
        raise OSError(f"could not fetch {url}: {e}") from e
    path.write_text(text, encoding="utf-8")
    return text


def valve_convars(ref: str = "master", refresh: bool = False, path: str | None = None) -> dict[str, ConVar]:
    if path is not None:
        return parse_dump(Path(path).read_text(encoding="utf-8"), require_help=True)
    url = VALVE_RAW.format(ref=ref, path=VALVE_CONVARS)
    return parse_dump(fetch(url, f"convars-{cache_ref(ref)}.txt", refresh or ref == "master"), require_help=True)


def valve_gameinfo(ref: str = "master", refresh: bool = False, path: str | None = None) -> str:
    if path is not None:
        return Path(path).read_text(encoding="utf-8")
    url = VALVE_RAW.format(ref=ref, path=VALVE_GI)
    return fetch(url, f"stock-gameinfo-{cache_ref(ref)}.gi", refresh or ref == "master")


def upstream_gameinfo(ref: str, refresh: bool = False) -> str:
    return fetch(UPSTREAM_RAW.format(ref=ref), f"upstream-gameinfo-{cache_ref(ref)}.gi", refresh or ref == "main")


def read_lines(path: Path) -> list[str]:
    return path.read_text(encoding="utf-8").splitlines()
