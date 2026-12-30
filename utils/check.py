#!/usr/bin/env python3
"""Offline validator for gameinfo.gi and docs/CHANGES.txt.

    python utils/check.py              run every check, print errors and a warning count, exit 1 on any error
    python utils/check.py --verbose    also list the warnings
    python utils/check.py --fix        also rewrite stale `line N` references in docs/CHANGES.txt
    python utils/check.py --hook post|stop   Claude Code hook mode (reads the hook JSON on stdin)

Errors (exit 1):
  - gameinfo.gi does not parse as KeyValues (unbalanced braces, unterminated quote, key without value)
  - a line has an odd number of double quotes (historical Deadlock Mod Manager compatibility check)
  - a guarded engine section key appears in ConVars or a key is both metadata and a scalar
  - a `line N  <name>` entry in docs/CHANGES.txt does not point at a declaration of <name>
Warnings:
  - duplicate direct ConVars assignments (runtime precedence unverified; --strict-duplicates makes these errors)
  - a double quote in comment prose in ConVars (a disabled setting's own value and quoted default tags are data)
  - an active tweak line has no [def: X] tag (OptimizationLock 4.0's leading `default: X |` comment column counts)
"""

from __future__ import annotations

import argparse
import difflib
import json
import re
import subprocess
import sys
from collections import defaultdict

import gi

# Only the specific repeated values in the pinned stock tail are exempt.
VALVE_DUPLICATES = {"snd_steamaudio_enable_pathing": ["0", "0"]}

CHANGES_REF_RE = re.compile(r"^(?P<pre>\s*line )(?P<num>\d+)(?P<gap>\s+)(?P<name>[A-Za-z_][\w.]*)")


def comment_part(line: str) -> str | None:
    """Text after the first // that is outside quotes, or None."""
    inq = False
    for j, ch in enumerate(line):
        if ch == '"':
            inq = not inq
        elif not inq and line.startswith("//", j):
            return line[j + 2:]
    return None


def quoted_prose(line: str) -> str | None:
    """Comment prose containing a double quote. A disabled setting's own value and the default tags are data."""
    text = comment_part(line)
    if text and gi.DISABLED.match(line):
        text = comment_part(text)
    text = gi.DEF_RE.sub("", text or "").strip()
    return text if '"' in text else None


def check_structure(text: str, lines: list[str], errors: list[str], warnings: list[str]) -> None:
    try:
        block = gi.gameinfo_root(text).section("ConVars")
    except ValueError as e:
        errors.append(f"gameinfo.gi: KeyValues parse error: {e}")
        return

    for i, line in enumerate(lines, 1):
        if line.count('"') % 2:
            errors.append(f"gameinfo.gi:{i}: odd number of double quotes: {line.strip()}")
            continue
        if not (block.open_line < i < block.end_line):
            continue
        if prose := quoted_prose(line):
            warnings.append(f"gameinfo.gi:{i}: double quote in comment prose: {prose}")


def check_settings(lines: list[str], errors: list[str], warnings: list[str], strict_duplicates: bool = False) -> None:
    try:
        all_settings = gi.settings(lines)
        root = gi.gameinfo_root("\n".join(lines))
    except ValueError:
        return  # already reported by check_structure

    # Duplicates among direct ConVars children (nested blocks like `rate { min ... }` are not convars).
    convars = root.section("ConVars")
    seen: dict[str, list[gi.Setting]] = defaultdict(list)
    for setting in all_settings:
        if setting.active:
            seen[setting.name].append(setting)
    if not seen:
        errors.append("gameinfo.gi: no active direct ConVars assignments")
    for name, entries in seen.items():
        if [s.value for s in entries] == VALVE_DUPLICATES.get(name) and all(s.region == "tail" for s in entries):
            continue
        if len(entries) > 1:
            where = [s.line for s in entries]
            (errors if strict_duplicates else warnings).append(
                f"gameinfo.gi: {name} is set {len(where)} times (lines {', '.join(map(str, where))}); runtime precedence unverified")

    for s in all_settings:
        if s.region == "tweak" and s.active and s.def_tag is None:
            warnings.append(f"gameinfo.gi:{s.line}: {s.name} has no [def: X] tag")

    for child in convars.children:
        if child.key in gi.GUARDED:
            errors.append(f"gameinfo.gi:{child.line}: engine section name {child.key} inside ConVars")
        if child.value is None and child.key in seen:
            errors.append(f"gameinfo.gi:{child.line}: ConVars/{child.key} used as both section and scalar")


def head_line_map(lines: list[str]) -> dict[int, int]:
    """Map 1-based line numbers of gameinfo.gi at git HEAD to the working copy (unchanged lines only)."""
    old = subprocess.run(
        ["git", "-C", str(gi.REPO), "show", "HEAD:experimental-config/gameinfo.gi"], capture_output=True, text=True, encoding="utf-8",
    )
    if old.returncode != 0:
        return {}
    sm = difflib.SequenceMatcher(None, old.stdout.splitlines(), lines, autojunk=False)
    out = {}
    for tag, i1, i2, j1, _ in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                out[i1 + k + 1] = j1 + k + 1
    return out


def check_changes(lines: list[str], errors: list[str], fix: bool) -> int:
    """Validate `line N  name` references in docs/CHANGES.txt. Returns the number of references rewritten."""
    try:
        root = gi.gameinfo_root("\n".join(lines))
    except ValueError:
        return 0  # Structural errors are reported separately. Never repair against an invalid tree.
    declarations = defaultdict(list)
    for path, _, line in gi.flatten(root) + list(gi.disabled_entries(root, lines)):
        declarations[path[-1]].append(line)
    changes = gi.CHANGES.read_text(encoding="utf-8").splitlines(keepends=True)
    moved = head_line_map(lines) if fix else {}
    rewritten = 0
    for idx, raw in enumerate(changes):
        m = CHANGES_REF_RE.match(raw)
        if not m:
            continue
        name, num = m.group("name"), int(m.group("num"))
        cands = declarations[name]
        if num in cands:
            continue
        # Follow an unchanged declaration from HEAD. Otherwise require an unambiguous match.
        if moved.get(num) in cands:
            cands = [moved[num]]
        where = f"docs/CHANGES.txt:{idx + 1}"
        if len(cands) == 1 and fix:
            new = str(cands[0])
            # Keep the name column where it was when the digit count changes (at least two spaces).
            gap = " " * max(2, len(m.group("gap")) - (len(new) - len(m.group("num"))))
            changes[idx] = m.group("pre") + new + gap + raw[m.end("gap"):]
            rewritten += 1
        elif len(cands) == 1:
            errors.append(f"{where}: line {num} does not declare {name}; it is on line {cands[0]} (run --fix)")
        elif not cands:
            errors.append(f"{where}: {name} not found in gameinfo.gi; if the line was removed, use `line --`")
        else:
            errors.append(f"{where}: line {num} does not declare {name}; ambiguous, candidates {cands}")
    if rewritten:
        gi.CHANGES.write_text("".join(changes), encoding="utf-8")
    return rewritten


def run(fix: bool, include_changes: bool = True, include_warnings: bool = True,
        path=gi.GI, strict_duplicates: bool = False) -> tuple[list[str], list[str], int]:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    errors: list[str] = []
    warnings: list[str] = []
    check_structure(text, lines, errors, warnings)
    check_settings(lines, errors, warnings, strict_duplicates)
    rewritten = check_changes(lines, errors, fix and not errors) if include_changes and path == gi.GI else 0
    label = str(path.relative_to(gi.REPO))
    errors = [e.replace("gameinfo.gi", label) for e in errors]
    warnings = [w.replace("gameinfo.gi", label) for w in warnings]
    return errors, (warnings if include_warnings else []), rewritten


def hook(mode: str) -> int:
    """Claude Code hook entry point. Exit 2 sends stderr back to Claude; anything else is non-blocking."""
    try:
        payload = json.load(sys.stdin)
    except json.JSONDecodeError:
        payload = {}

    if mode == "post":
        path = str((payload.get("tool_input") or {}).get("file_path", ""))
        if not path.replace("\\", "/").endswith(("experimental-config/gameinfo.gi", "stable-config/gameinfo.gi", "docs/CHANGES.txt")):
            return 0
        # Mid-edit, docs/CHANGES.txt line numbers are expected to lag; only structural breakage blocks here.
        errors = [e for config in gi.config_paths("both")
                  for e in run(False, include_changes=False, include_warnings=False, path=config)[0]]
    else:  # stop
        if payload.get("stop_hook_active"):
            return 0  # already blocked once this turn; do not loop
        dirty = subprocess.run(
            ["git", "-C", str(gi.REPO), "status", "--porcelain", "--", "experimental-config/gameinfo.gi", "stable-config/gameinfo.gi", "docs/CHANGES.txt"],
            capture_output=True, text=True,
        ).stdout.strip()
        if not dirty:
            return 0
        errors = [e for config in gi.config_paths("both") for e in run(False, path=config)[0]]
    if not errors:
        return 0
    print("utils/check.py found problems (run `python utils/check.py`, `--fix` renumbers docs/CHANGES.txt):", file=sys.stderr)
    for e in errors:
        print(f"  {e}", file=sys.stderr)
    return 2


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    gi.add_config_argument(ap)
    ap.add_argument("--strict-duplicates", action="store_true", help="treat duplicate ConVar assignments as errors")
    ap.add_argument("--fix", action="store_true", help="rewrite stale line numbers in docs/CHANGES.txt")
    ap.add_argument("--hook", choices=("post", "stop"), help="Claude Code hook mode")
    ap.add_argument("-v", "--verbose", action="store_true", help="list warnings instead of only counting them")
    args = ap.parse_args()
    if args.hook:
        return hook(args.hook)

    if args.fix and args.config == "stable":
        ap.error("--fix only renumbers experimental references; use --config experimental or both")
    errors, warnings, rewritten = [], [], 0
    for path in gi.config_paths(args.config):
        err, warn, count = run(args.fix, path=path, strict_duplicates=args.strict_duplicates)
        errors.extend(err)
        warnings.extend(warn)
        rewritten += count
    if rewritten:
        print(f"fixed {rewritten} line reference(s) in docs/CHANGES.txt")
    if args.verbose:
        for w in warnings:
            print(f"warning: {w}")
    for e in errors:
        print(f"error: {e}")
    hint = " (--verbose lists them)" if warnings and not args.verbose else ""
    print(f"{len(errors)} error(s), {len(warnings)} warning(s){hint}")
    return 1 if errors else 0


if __name__ == "__main__":
    gi.run_cli(main)
