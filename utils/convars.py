#!/usr/bin/env python3
"""Look up and audit convars against Valve's dump (SteamTracking/GameTracking-Deadlock DumpSource2/convars.txt).

    python utils/convars.py lookup NAME [NAME ...]   default, range, flags and description; prefix* globs work
    python utils/convars.py audit                    check every ConVars setting in gameinfo.gi against the dump
    python utils/convars.py diff OLDREF [NEWREF]     compare registrations between GameTracking captures
    python utils/convars.py diff --old-file OLD --new-file NEW    same comparison offline

Common options: --ref REF (GameTracking commit or branch, default master), --dump FILE (use a local convars.txt),
--refresh (ignore the cache in utils/.cache).

Audit findings:
  error    active line with gameinfo_cannot_override or outside the dump's declared [min, max]
  warn     name absent from this dump (not proof of removal), or gamedll-only registration
  warn     archive-flagged active line whose value differs from Valve's default (a saved value may override it)
  warn     [def: X] tag that disagrees with Valve's default (or says gone for a convar that exists)
  info     active line whose value equals Valve's default (a pin; fine if deliberate)
"""

from __future__ import annotations

import argparse
import fnmatch
from decimal import Decimal

import gi


def describe(cv: gi.ConVar) -> str:
    rng = ""
    if cv.min is not None or cv.max is not None:
        rng = f"  range [{cv.min if cv.min is not None else '-inf'}, {cv.max if cv.max is not None else 'inf'}]"
    if cv.enum:
        rng += f"  enum {cv.enum}"
    return f"{cv.name} = {cv.default!r}{rng}\n    flags: {' '.join(sorted(cv.flags)) or '-'}\n    {cv.description or '<no description>'}"


def scope(cv: gi.ConVar) -> str:
    if "gameinfo_cannot_override" in cv.flags:
        return "blocked"
    if "gamedll" in cv.flags and "clientdll" not in cv.flags and "replicated" not in cv.flags:
        return "server"
    return "client" if "clientdll" in cv.flags else "engine/unspecified"


def in_range(value: str, cv: gi.ConVar) -> bool:
    if cv.min is None and cv.max is None:
        return True
    v = gi.scalar_number(value)
    if v is None:
        return False
    if cv.min is not None and v < Decimal(cv.min):
        return False
    if cv.max is not None and v > Decimal(cv.max):
        return False
    return True


def cmd_lookup(dump: dict[str, gi.ConVar], names: list[str], path=gi.GI) -> int:
    lines = gi.read_lines(path)
    ours = {}
    for s in gi.settings(lines):
        ours.setdefault(s.name, []).append(s)
    rc = 0
    for pat in names:
        hits = sorted(n for n in dump.keys() | ours.keys() if fnmatch.fnmatchcase(n, pat))
        if not hits:
            print(f"{pat}: absent from this captured dump; removal, rename, build/platform availability or typo not resolved")
            rc = 1
        for n in hits:
            if n in dump:
                print(describe(dump[n]))
                print(f"    registration scope: {scope(dump[n])}")
            else:
                print(f"{n}: absent from this captured dump, status unknown")
                rc = 1
            for s in ours.get(n, []):
                state = "active" if s.active else "commented"
                print(f"    gameinfo.gi:{s.line} ({s.region}, {state}) = {s.value!r}")
            print()
    return rc


def cmd_audit(dump: dict[str, gi.ConVar], show_pins: bool, path=gi.GI) -> int:
    lines = gi.read_lines(path)
    errors = warns = 0
    settings = gi.settings(lines)
    if not any(s.active and s.name in dump for s in settings):
        raise ValueError("no active ConVars matched the supplied registrations, check both inputs")
    for s in settings:
        cv = dump.get(s.name)
        tag = s.def_tag
        where = f"gameinfo.gi:{s.line} {s.name}"
        if cv is None:
            if s.active or tag is not None:
                print(f"warn   {where}: absent from this dump; status unknown, not proof of removal")
                warns += 1
            continue
        if tag == "gone":
            print(f"warn   {where}: tagged [def: gone] but exists (default {cv.default!r})")
            warns += 1
        elif tag is not None and gi.normalize(tag) != gi.normalize(cv.default):
            print(f"warn   {where}: tag [def: {tag}] but Valve's default is {cv.default!r}")
            warns += 1
        if not s.active:
            continue
        sc = scope(cv)
        if sc == "blocked":
            print(f"error  {where}: gameinfo_cannot_override: flagged as not overridable by gameinfo")
            errors += 1
        elif sc == "server":
            print(f"warn   {where}: gamedll-only registration: do not infer a client performance benefit; online authority needs verification")
            warns += 1
        if "archive" in cv.flags and gi.normalize(s.value) != gi.normalize(cv.default):
            print(f"warn   {where}: archive: check saved values and launch options. Saved values matched readbacks for "
                  "five names on one profile (owner probe 2026-11-03, build 6842)")
            warns += 1
        if not in_range(s.value, cv):
            print(f"error  {where}: {s.value!r} invalid or outside [{cv.min}, {cv.max}] (runtime handling not tested)")
            errors += 1
        if show_pins and gi.normalize(s.value) == gi.normalize(cv.default):
            print(f"info   {where}: equals Valve's default {cv.default!r} (pin)")
    print(f"{errors} error(s), {warns} warning(s)")
    return 1 if errors else 0


def cmd_diff(old: dict[str, gi.ConVar], new: dict[str, gi.ConVar], path=gi.GI) -> int:
    lines = gi.read_lines(path)
    ours = {}
    for s in gi.settings(lines):
        ours.setdefault(s.name, []).append(s)

    def mark(name: str) -> str:
        matches = ours.get(name, [])
        return "".join(f"   <- gameinfo.gi:{s.line} ({'active' if s.active else 'commented'})" for s in matches)

    removed = sorted(set(old) - set(new))
    added = sorted(set(new) - set(old))
    changed = []
    for n in sorted(set(old) & set(new)):
        a, b = old[n], new[n]
        diffs = []
        if a.default != b.default:
            diffs.append(f"default {a.default!r} -> {b.default!r}")
        if (a.min, a.max) != (b.min, b.max):
            diffs.append(f"range [{a.min}, {a.max}] -> [{b.min}, {b.max}]")
        if a.enum != b.enum:
            diffs.append(f"enum {a.enum!r} -> {b.enum!r}")
        if a.flags != b.flags:
            plus, minus = sorted(b.flags - a.flags), sorted(a.flags - b.flags)
            diffs.append("flags " + " ".join([f"+{f}" for f in plus] + [f"-{f}" for f in minus]))
        if a.description != b.description:
            diffs.append(f"help {a.description!r} -> {b.description!r}")
        if diffs:
            changed.append((n, diffs))
    print(f"Absent from new dump ({len(removed)}; removal not established):")
    for n in removed:
        print(f"  {n}{mark(n)}")
    print(f"Added ({len(added)}):")
    for n in added:
        enum = f"  enum {new[n].enum}" if new[n].enum else ""
        print(f"  {n} = {new[n].default!r}{enum}  [{' '.join(sorted(new[n].flags))}]{mark(n)}")
    print(f"Changed ({len(changed)}):")
    for n, d in changed:
        print(f"  {n}: {'; '.join(d)}{mark(n)}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    gi.add_config_argument(ap)
    ap.add_argument("--ref", type=gi.nonempty, help="GameTracking-Deadlock commit or branch (default master)")
    ap.add_argument("--dump", type=gi.nonempty, help="local convars.txt instead of downloading")
    ap.add_argument("--refresh", action="store_true", help="re-download even if cached")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("lookup")
    p.add_argument("names", nargs="+")
    p = sub.add_parser("audit")
    p.add_argument("--pins", action="store_true", help="also list active lines equal to Valve's default")
    p = sub.add_parser("diff")
    p.add_argument("old", type=gi.nonempty, nargs="?")
    p.add_argument("new", type=gi.nonempty, nargs="?")
    p.add_argument("--old-file", type=gi.nonempty, help="local old convars.txt")
    p.add_argument("--new-file", type=gi.nonempty, help="local new convars.txt")
    args = ap.parse_args()

    paths = gi.config_paths(args.config)
    results = []
    if args.cmd == "diff":
        if args.ref or args.dump:
            ap.error("diff expects positional refs or --old-file and --new-file")
        if args.old_file or args.new_file:
            if not (args.old_file and args.new_file) or args.old or args.refresh:
                ap.error("offline diff requires both local files and no refs or --refresh")
            old, new = (gi.valve_convars(path=file) for file in (args.old_file, args.new_file))
        else:
            if not args.old:
                ap.error("diff requires OLDREF or paired local files")
            old, new = (gi.valve_convars(ref, args.refresh) for ref in (args.old, args.new or "master"))
        for path in paths:
            print(f"Config: {path.relative_to(gi.REPO)}")
            results.append(cmd_diff(old, new, path))
    else:
        dump = gi.valve_convars(args.ref or "master", args.refresh, args.dump)
        for path in paths:
            print(f"Config: {path.relative_to(gi.REPO)}")
            results.append(cmd_lookup(dump, args.names, path) if args.cmd == "lookup"
                           else cmd_audit(dump, args.pins, path))
    return max(results, default=0)


if __name__ == "__main__":
    gi.run_cli(main)
