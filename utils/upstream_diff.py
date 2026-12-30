#!/usr/bin/env python3
"""What changed upstream (Sqooky/OptimizationLock, "Sqooky's .gi/gameinfo.gi") since the last adopted baseline.

    python utils/upstream_diff.py                       from the adopted commit (sources.json) to main
    python utils/upstream_diff.py --from 2b994f6 --to main

For every convar whose upstream state changed (added, removed, value changed, commented or uncommented) it prints
the old and new upstream state and this config's current state, so each one can be adopted or skipped on purpose.
Engine-section changes are listed too. A comparison is not authorization to change owner-approved settings.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import compare
import gi

MANIFEST = gi.REPO / "docs/reference/sources.json"


def last_synced() -> str:
    """Check-only entries and comparison pins are independent of the base used for adoption."""
    ref = json.loads(MANIFEST.read_text(encoding="utf-8")).get("upstream_adopted_commit")
    if not isinstance(ref, str) or not re.fullmatch("[0-9a-f]{40}", ref):
        raise ValueError("missing or invalid upstream_adopted_commit in sources.json, pass --from")
    return ref


def convar_state(text: str) -> dict[str, list[tuple[bool, str]]]:
    """All active/disabled declarations in order; do not collapse duplicate assignments."""
    out: dict[str, list[tuple[bool, str]]] = {}
    for setting in gi.settings(text.splitlines()):
        out.setdefault(setting.name, []).append((setting.active, setting.value))
    return out


def show(values) -> str:
    if values is None:
        return "(absent)"
    return "; ".join(f'"{value}"' if active else f'(commented "{value}")' for active, value in values)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    gi.add_config_argument(ap)
    ap.add_argument("--from", type=gi.nonempty, dest="old", help="upstream commit to diff from (default: adopted baseline in sources.json)")
    ap.add_argument("--to", type=gi.nonempty, dest="new", help="upstream ref to diff to (default main)")
    ap.add_argument("--old-file", type=Path, help="local old upstream gameinfo.gi")
    ap.add_argument("--new-file", type=Path, help="local new upstream gameinfo.gi")
    ap.add_argument("--refresh", action="store_true", help="re-download even if cached")
    args = ap.parse_args()
    if bool(args.old_file) != bool(args.new_file):
        ap.error("--old-file and --new-file must be supplied together")
    if args.old_file:
        if args.old or args.new or args.refresh:
            ap.error("use local files or upstream refs, not both")
        old_ref, new_ref = args.old_file, args.new_file
        old_text, new_text = (path.read_bytes().decode("utf-8") for path in (old_ref, new_ref))
    else:
        old_ref, new_ref = args.old or last_synced(), args.new or "main"
        old_text, new_text = (gi.upstream_gameinfo(ref, args.refresh) for ref in (old_ref, new_ref))
    print(f"Upstream OptimizationLock A: {old_ref} -> B: {new_ref}")
    old_cv, new_cv = convar_state(old_text), convar_state(new_text)
    if old_text == new_text:
        print("Identical gameinfo.gi text.")
        return 0
    ours = {path.parent.name: convar_state(path.read_text(encoding="utf-8"))
            for path in gi.config_paths(args.config)}
    changed = sorted(n for n in set(old_cv) | set(new_cv) if old_cv.get(n) != new_cv.get(n))
    print(f"\nConVars changed upstream ({len(changed)}):")
    for n in changed:
        local = " | ".join(f"{label}: {show(state.get(n))}" for label, state in ours.items())
        print(f"  {n}: {show(old_cv.get(n))} -> {show(new_cv.get(n))}   {local}")

    a, b = gi.declarations(old_text), gi.declarations(new_text)
    compare.show_ordered(a, b)
    if a == b:
        print("Only comments or formatting changed within the supported syntax.")
    return 0


if __name__ == "__main__":
    gi.run_cli(main)
