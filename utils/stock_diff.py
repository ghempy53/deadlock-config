#!/usr/bin/env python3
"""Compare gameinfo.gi with Valve's stock file (SteamTracking/GameTracking-Deadlock game/citadel/gameinfo.gi).

    python utils/stock_diff.py                 against GameTracking master
    python utils/stock_diff.py --ref 8c7cf4e   against a specific GameTracking commit
    python utils/stock_diff.py --stock FILE    against a local stock copy (e.g. a backup from your install)

The comparison is semantic (KeyValues entries in order), so quoting, tabs and comments do not count.
  error  a historically guarded section differs from stock, or a top-level key such as PGIVersion differs
         (a compatibility warning, not proof of a current matchmaking rejection)
  warn   another non-ConVars section differs (FileSystem is expected to: mod SearchPaths)
  warn   a stock ConVars entry is missing here or has a different value (fps_max / fps_max_ui are deliberate)
  warn   a stock-tail entry here is no longer in Valve's stock file
"""

from __future__ import annotations

import argparse
import difflib
from collections import defaultdict

import gi

DELIBERATE_CONVARS = {"fps_max", "fps_max_ui"}
EXPECTED_DIFF_SECTIONS = {"FileSystem"}


def show_diff(a: list[str], b: list[str]) -> None:
    for line in difflib.unified_diff(a, b, "stock", "ours", n=1, lineterm=""):
        if not line.startswith(("---", "+++", "@@")):
            print(f"         {line}")


def sections(root: gi.KV):
    result = defaultdict(list)
    for c in root.children:
        if c.value is None and c.key != "ConVars":
            result[c.key].append(c)
    return result


def compare_convars(ours: gi.KV, stock: gi.KV) -> int:
    """Compare the complete inherited tail separately from earlier custom assignments."""
    if not any(c.value is not None for c in stock.children):
        raise ValueError("stock file contains no direct ConVars assignments")
    warns = 0
    # Only split off custom lines when stock actually starts with the range block.
    tail = gi.stock_tail_index(ours) if gi.stock_tail_index(stock) == 0 else 0

    expected, actual = defaultdict(list), defaultdict(list)
    stock_scalars, ours_scalars = gi.flatten(stock), gi.flatten(ours)
    for p, value, _ in stock_scalars:
        expected[p].append(value)
    for p, value, line in ours_scalars:
        actual[p].append((value, line))
    for p, values in expected.items():
        hits = actual[p]
        normalized = {gi.normalize(v) for v in values}
        different = any(gi.normalize(value) not in normalized for value, _ in hits)
        if not different and len(hits) == len(values):
            continue
        got = ", ".join(f"{value!r} (line {line})" for value, line in hits) or "(missing)"
        intentional = len(p) == 1 and p[0] in DELIBERATE_CONVARS and [v for v, _ in hits] == ["0"]
        conflict = (different and not intentional) or len(hits) < len(values)
        print(f"{'warn' if conflict else 'info'}   ConVars {'/'.join(p)}: stock {values!r}, ours {got}")
        warns += conflict

    # Check exact order and multiplicity, including repeated keys, boundaries and empty sections.
    # A tweak at the top must not hide the removal or relocation of an identical inherited line.
    def shape(nodes):
        return [(c.key, shape(c.children) if c.value is None else None) for c in nodes]

    inherited = [c for c in ours.children[:tail] if c.value is None] + ours.children[tail:]
    if shape(stock.children) != shape(inherited):
        print("warn   ConVars stock declarations differ in structure, order or multiplicity:")
        show_diff(gi.ordered_entries(stock.children), gi.ordered_entries(inherited))
        warns += 1
    else:
        # Even when the same set of duplicate values is present, their sequence can differ.
        for (p, value, _), (_, got, line) in zip(stock_scalars, ours_scalars[-len(stock_scalars):]):
            if len(expected[p]) > 1 and gi.normalize(value) != gi.normalize(got):
                print(f"warn   ConVars {'/'.join(p)}: expected {value!r} at this occurrence, ours {got!r} (line {line})")
                warns += 1
    return warns


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    gi.add_config_argument(ap)
    ap.add_argument("--ref", type=gi.nonempty, default="master", help="GameTracking-Deadlock commit or branch (default master)")
    ap.add_argument("--stock", type=gi.nonempty, help="local stock gameinfo.gi instead of downloading")
    ap.add_argument("--refresh", action="store_true", help="re-download even if cached")
    args = ap.parse_args()

    stock_text = gi.valve_gameinfo(args.ref, args.refresh, args.stock)
    results = []
    for path in gi.config_paths(args.config):
        print(f"Config: {path.relative_to(gi.REPO)}")
        results.append(compare(path, stock_text))
    return max(results, default=0)


def compare(path, stock_text: str) -> int:
    ours_text = path.read_text(encoding="utf-8")
    ours = gi.gameinfo_root(ours_text)
    stock = gi.gameinfo_root(stock_text)
    errors = warns = 0

    # Keep repeated scalars and their positions relative to sections.
    a = [(c.key, c.value) for c in stock.children]
    b = [(c.key, c.value) for c in ours.children]
    if a != b:
        print("error  top-level declarations differ from stock:")
        show_diff([repr(entry) for entry in a], [repr(entry) for entry in b])
        errors += 1

    s_sec, o_sec = sections(stock), sections(ours)
    for name in dict.fromkeys([*s_sec, *o_sec]):
        before, after = gi.ordered_entries(s_sec[name]), gi.ordered_entries(o_sec[name])
        if before == after:
            continue
        guarded = name in gi.GUARDED
        errors += guarded
        warns += not guarded
        note = " (mod SearchPaths expected, review all differences)" if name in EXPECTED_DIFF_SECTIONS else ""
        print(f"{'error' if guarded else 'warn '}  section {name} differs from stock{note}:")
        show_diff(before, after)

    warns += compare_convars(ours.section("ConVars"), stock.section("ConVars"))
    print(f"{errors} error(s), {warns} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    gi.run_cli(main)
