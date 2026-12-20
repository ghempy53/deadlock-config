#!/usr/bin/env python3
"""Generate or check the stable nondefault report from the reviewed offline snapshot."""
from __future__ import annotations

import argparse
import hashlib
import re
from pathlib import Path
import sys
from dataclasses import dataclass

import gi


STABLE = gi.REPO / "stable-config" / "gameinfo.gi"
OUT = gi.REPO / "docs" / "STABLE-NONDEFAULT-CONVARS.md"
VALVE_REPO = "https://github.com/SteamTracking/GameTracking-Deadlock"
HEADER_RE = re.compile(r"^\s*//\s*(?:=+|-{3})\s*(?P<title>[^=\-\\][^=\\]*?)\s*(?:=+|-{3})\s*$")
FLAGS = ("replicated", "cheat", "developmentonly", "archive", "gameinfo_cannot_override")


@dataclass
class Setting:
    line: int
    name: str
    value: str


def stock_values(rows):
    result = {}
    for row in rows:
        path = row["path"]
        if row["active"] and path.startswith("ConVars/") and path.count("/") == 1 and row["kind"] == "scalar":
            result.setdefault(path.split("/")[1], []).append(row["value"])
    return result


def groups(lines: list[str], tail_start: int) -> dict[int, str]:
    """1-based line -> the nearest header comment above it: Sqooky's `// === X ===` and `// --- X ---` headers, then
    Valve's plain `// X` paragraph comments from tail_start on."""
    out, main, sub = {}, "", ""
    for i, raw in enumerate(lines, 1):
        text = raw.strip()
        if i == tail_start:
            main, sub = "Valve stock tail", ""
        m = HEADER_RE.match(raw)
        if m and i < tail_start:
            title = m.group("title").strip().rstrip(".")
            if text.startswith("// ---") or text.startswith("//---"):
                sub = title
            else:
                main, sub = title, ""
        elif i > tail_start and text.startswith("//") and not gi.SETTING_RE.match(raw):
            sub = text.lstrip("/ ").rstrip(".:")
        elif i > tail_start and not text:
            sub = ""  # Valve's comments label the paragraph below them
        out[i] = f"{main} / {sub}" if sub else main
    return out


def flags_of(name: str, value: str, cv: gi.ConVar | None, stock: dict[str, list[str]], dups: set[str]) -> str:
    if cv is None:
        f = ["absent from captured dump; status unresolved"]
    else:
        f = [x for x in FLAGS if x in cv.flags]
        if "gamedll" in cv.flags and "clientdll" not in cv.flags and "replicated" not in cv.flags:
            f.append("gamedll-only registration")
    if cv is None and any(gi.normalize(x) == gi.normalize(value) for x in stock.get(name, ())):
        f.append("also matches stock")
    if name in stock and any(gi.normalize(x) != gi.normalize(value) for x in stock[name]):
        f.append("stock assignments: " + "; ".join(stock[name]))
    if name in dups:
        f.append("duplicate assignments; runtime precedence unverified")
    return ", ".join(f)


def cell(s: str) -> str:
    return f"`{s}`" if s != "" else "`\"\"`"


def captured(name, record):
    return gi.ConVar(name=name, **{**record, "flags": set(record["flags"])})


def partition(active, dump, stock):
    """Split occurrences by evidence first. Matching stock alone says nothing about defaults."""
    custom, matching, unknown, equal = [], [], [], []
    for s in active:
        cv = dump.get(s.name)
        value = gi.normalize(s.value)
        if cv is None:
            unknown.append(s)
        elif gi.normalize(cv.default) == value:
            equal.append(s)
        elif any(gi.normalize(v) == value for v in stock.get(s.name, ())):
            matching.append(s)
        else:
            custom.append(s)
    return custom, matching, unknown, equal


def report(manifest, snapshot):
    ref, build = manifest["valve_commit"], manifest["build"]
    dump = {name: captured(name, cv) for name, cv in snapshot["convars"].items()}
    stock = stock_values(snapshot["stock"])
    lines = gi.read_lines(STABLE)
    convars = gi.gameinfo_root("\n".join(lines)).section("ConVars")
    if convars is None:
        raise ValueError("stable config has no ConVars section")
    active = [Setting(c.line, c.key, c.value) for c in convars.children if c.value is not None]
    tail_start = gi.stock_tail_line(convars, len(lines) + 1)
    grp = groups(lines, tail_start)
    counts = {}
    for setting in active:
        counts[setting.name] = counts.get(setting.name, 0) + 1
    dups = {name for name, count in counts.items() if count > 1}

    if any("ConVars/" + item.name not in snapshot["covered_paths"] for item in active):
        raise ValueError("Refresh reference coverage before generating the stable report")
    ours, valves, unknown, equal = partition(active, dump, stock)

    def row(s: Setting) -> str:
        cv = dump.get(s.name)
        dflt = cell(cv.default.strip('"')) if cv else "Unknown"
        return (f"| {s.line} | `{s.name}` | {cell(s.value)} | {dflt} | {grp.get(s.line, '')} "
                f"| {flags_of(s.name, s.value, cv, stock, dups)} |")

    head = "| Line | Convar | Stable | Valve default | Group | Flags |\n| ---: | --- | --- | --- | --- | --- |"
    today = manifest["research_date"]
    short = ref[:7]
    doc = f"""# Stable assignments compared with registered defaults

Evidence reviewed {today}. Generated by `python3 utils/nondefaults.py` from [`stable-config/gameinfo.gi`](../stable-config/gameinfo.gi)
(upstream comparison: OptimizationLock `{manifest['upstream_commit']}`; adoption history and owner edits are in [CONFIGS.md](CONFIGS.md)).
Valve data: [GameTracking-Deadlock `{short}`]({VALVE_REPO}/tree/{ref}), build {build} (`DumpSource2/convars.txt` and
`game/citadel/gameinfo.gi`). Regenerate after every upstream sync or game patch; don't edit by hand.

Of **{len(active)} active direct assignments**, **{len(ours) + len(valves)} differ** from registered defaults,
**{len(equal)} match** (omitted below) and **{len(unknown)} have unknown defaults**. Counts include repeats.

- Disabled examples and nested metadata are excluded. Values are compared after normalising booleans
  (`true`/`1`, `false`/`0`) and number formats, so `"1.0"` equals a default of `1`.
- **Flags** are captured registration metadata, not a runtime test. `replicated` marks server synchronization;
  `gamedll-only registration` is not evidence of an online client performance benefit; `gameinfo_cannot_override`
  explicitly disallows gameinfo overrides. `archive`, `cheat` and `developmentonly` do not establish load order,
  menu precedence or successful startup application. Absent names remain unresolved, not proven removed.
  `stock assignments: X` lists stock declarations when they differ. Duplicate occurrences are retained without assuming a winner.
- **Explanations survive regeneration:** use the [complete setting reference](SETTING-REFERENCE.md), backed by
  durable metadata in `docs/reference/`, for purpose, provenance, applicability, trade-offs and unresolved tests.
  This generated report is an assignment inventory, not a list of effective changes.
- **Line** is the line in `stable-config/gameinfo.gi`; **Group** is the nearest section header above it.

## Different from default without a stock match ({len(ours)})

{head}
""" + "\n".join(map(row, ours)) + f"""

## Different from default and matching stock ({len(valves)})

A matching declaration does not establish which layer supplies the live value.

{head}
""" + "\n".join(map(row, valves)) + f"""

## Unknown registered defaults ({len(unknown)})

These assignments have no matching ConVar record in this capture. A stock match cannot supply a missing
registered default. These rows are excluded from both nondefault counts.

{head}
""" + "\n".join(map(row, unknown)) + "\n"
    return doc


def main() -> int:
    import reference

    ap = argparse.ArgumentParser(description=__doc__)
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--stdout", action="store_true")
    mode.add_argument("--check", action="store_true")
    # Existing pinned invocations can also verify the raw inputs independently.
    for option in ("ref", "build", "date", "upstream-ref", "dump", "stock"):
        ap.add_argument("--" + option, type=gi.nonempty, help="optional cross-check against the reviewed manifest")
    args = ap.parse_args()
    manifest = reference.load_json(reference.MANIFEST)
    snapshot = reference.load_json(reference.SNAPSHOT)
    reference.validate_snapshot(manifest, snapshot)
    for arg, key in (("ref", "valve_commit"), ("build", "build"), ("date", "research_date"),
                     ("upstream_ref", "upstream_commit")):
        value = getattr(args, arg)
        if value is not None and value != str(manifest[key]):
            ap.error(f"{arg} differs from {key}. Refresh the pinned reference before generating.")
    if bool(args.dump) != bool(args.stock):
        ap.error("provide both --dump and --stock")
    if args.dump:
        for path, name in ((args.dump, "convars.txt"), (args.stock, "stock-gameinfo.gi")):
            if hashlib.sha256(Path(path).read_bytes()).hexdigest() != manifest["files"][name]["sha256"]:
                ap.error(f"{name}: SHA-256 mismatch")
        raw = gi.valve_convars(path=args.dump)
        for name, entry in snapshot["convars"].items():
            if raw.get(name) != captured(name, entry):
                ap.error(f"{name}: snapshot and dump disagree")
        if any(name in raw for name in snapshot["unregistered"]):
            ap.error("snapshot misses a registration")
        if reference.inventory(Path(args.stock).read_text(encoding="utf-8"))[0] != snapshot["stock"]:
            ap.error("snapshot and stock disagree")

    doc = report(manifest, snapshot)
    if args.stdout:
        sys.stdout.write(doc)
    elif args.check:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != doc:
            sys.exit("Stale stable report. Run python3 utils/reference.py")
    else:
        OUT.write_text(doc, encoding="utf-8")
        print(f"wrote {OUT.relative_to(gi.REPO)}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError, KeyError, TypeError) as error:
        sys.exit(f"error: {error}")
