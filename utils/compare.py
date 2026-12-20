#!/usr/bin/env python3
"""Compare the declared settings of two gameinfo.gi files.

    python3 utils/compare.py                                   stable vs experimental
    python3 utils/compare.py A.gi B.gi                         any two files
    python3 utils/compare.py --defaults                        also show Valve's default for each convar (downloads the dump)

Groups normalized active ConVar differences by name, then shows an ordered diff of all declarations including
raw values, disabled examples and empty sections. No runtime precedence is inferred.
"""

from __future__ import annotations

import argparse
import difflib
from pathlib import Path

import gi

DEFAULT_A = gi.REPO / "stable-config" / "gameinfo.gi"
DEFAULT_B = gi.GI


def load(path: Path) -> tuple[dict[str, list[str]], list[str], list[str]]:
    """Active ConVars by name, all ordered declarations, and duplicate names."""
    text = path.read_text(encoding="utf-8")
    root = gi.gameinfo_root(text)
    convars: dict[str, list[str]] = {}
    for entry in root.section("ConVars").children:
        if entry.value is not None:
            convars.setdefault(entry.key, []).append(entry.value)
    ordered = gi.ordered_entries(root.children, gi.disabled_entries(root, text.splitlines()))
    return convars, ordered, [name for name, values in convars.items() if len(values) > 1]


def show_ordered(a: list[str], b: list[str]) -> None:
    print("\nOrdered declarations (including disabled examples, empty sections and raw values):")
    if a == b:
        print("  No differences.")
    else:
        for line in difflib.unified_diff(a, b, "A", "B", n=1, lineterm=""):
            print(line)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("a", nargs="?", type=Path, default=DEFAULT_A)
    ap.add_argument("b", nargs="?", type=Path, default=DEFAULT_B)
    ap.add_argument("--defaults", action="store_true", help="annotate convars with Valve's default (network)")
    ap.add_argument("--ref", type=gi.nonempty, default="master", help="GameTracking ref for --defaults")
    ap.add_argument("--dump", type=gi.nonempty, help="local dump for --defaults")
    args = ap.parse_args()

    dump = gi.valve_convars(args.ref, path=args.dump) if args.defaults or args.dump else {}

    def dflt(name: str) -> str:
        cv = dump.get(name)
        return f"  [def: {cv.default}]" if cv else ("  [not in dump]" if dump else "")

    rel = lambda p: p.resolve().relative_to(gi.REPO) if p.resolve().is_relative_to(gi.REPO) else p
    a_cv, a_order, a_dups = load(args.a)
    b_cv, b_order, b_dups = load(args.b)
    print(f"A: {rel(args.a)}  ({len(a_cv)} active ConVar names)")
    print(f"B: {rel(args.b)}  ({len(b_cv)} active ConVar names)")
    for label, values, dups in (("A", a_cv, a_dups), ("B", b_cv, b_dups)):
        if dups:
            print(f"{label} duplicates (file order, runtime precedence unverified):")
            for name in sorted(dups):
                print(f"  {name}: {values[name]!r}")

    only_a = sorted(set(a_cv) - set(b_cv))
    only_b = sorted(set(b_cv) - set(a_cv))
    diff = sorted(n for n in set(a_cv) & set(b_cv) if [gi.normalize(x) for x in a_cv[n]] != [gi.normalize(x) for x in b_cv[n]])
    w = max(map(len, only_a + only_b + diff), default=0) + 2

    print(f"\nConVars only in A ({len(only_a)}):")
    for n in only_a:
        print(f"  {n:<{w}}{a_cv[n]!r}{dflt(n)}")
    print(f"\nConVars only in B ({len(only_b)}):")
    for n in only_b:
        print(f"  {n:<{w}}{b_cv[n]!r}{dflt(n)}")
    print(f"\nConVars set in both, different values ({len(diff)}):")
    for n in diff:
        print(f"  {n:<{w}}A {a_cv[n]!r:<12} B {b_cv[n]!r}{dflt(n)}")

    show_ordered(a_order, b_order)
    return 0


if __name__ == "__main__":
    gi.run_cli(main)
