#!/usr/bin/env python3
"""Check OptimizationLock main against the pins. Print a verdict, the changed settings and drafts to publish.

    python3 utils/sync.py            check the live upstream head
    python3 utils/sync.py --record   also record a setting change: pins, reference, CHANGES entry, validation
    python3 utils/sync.py --valve    first compare the pinned Valve files with the mirror head, only on request
    python3 utils/sync.py --valve --record   repin a changed Valve capture and validate, leaving upstream alone

It never edits a config. While a change needs a decision it prints the merge commands instead and --record stops.
Commits that change no setting are only reported. The comparison pin stays, so the next check lists them again.
The adopted baseline moves only once the configs took every change that the owner decisions don't keep out.
"""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from datetime import datetime, timezone
import os
from pathlib import Path
import re
import subprocess
import tempfile
import textwrap
import urllib.error
import urllib.request

import gi
import reference
from upstream_diff import show
import validate

UPSTREAM = f"https://github.com/{reference.UPSTREAM_REPO}"
VALVE = f"https://github.com/{reference.VALVE_REPO}"
DECISIONS = gi.REPO / "docs/CONFIGS.md"
GAMEINFO = "upstream-gameinfo.gi"


@dataclass
class Upstream:
    head: str
    committed: datetime
    commits: list[tuple[str, str]]  # hash and subject since the comparison pin, oldest first
    files: list[str]  # changed since the comparison pin
    rewritten: bool  # the comparison pin is no longer an ancestor
    sha256: dict[str, str]  # new hashes of the pinned upstream files that changed
    texts: dict[str, bytes]  # gameinfo.gi by commit


@dataclass
class Capture:
    head: str
    files: dict[str, bytes | None]  # every pinned Valve file, None when the mirror no longer has it
    changed: list[str]


@dataclass
class Change:
    """A setting upstream changed. A state lists (active, value) per declaration and is None when absent."""
    path: str
    status: str
    fresh: bool  # since the comparison pin, otherwise reviewed earlier
    old: list | None
    new: list | None
    main: dict[str, list | None]
    ours: dict[str, list | None]


@dataclass
class Draft:
    """One list of facts for the CHANGES entry and the PR, so they can't disagree."""
    title: str
    heading: str
    outcome: str
    rows: list[str]  # changed config lines
    facts: list[str]
    link: str

    def entry(self):
        text = textwrap.fill(" ".join(self.facts + ["Untested in game."] * bool(self.rows)), 118, initial_indent="  ",
                             subsequent_indent="  ", break_on_hyphens=False, break_long_words=False)
        return "\n".join([f"{self.heading} ({today()} UTC)", *self.rows, text])

    def body(self, result, command="utils/validate.py"):
        hashes = ", ".join(f"{name} `{reference.digest(path.read_bytes())[:8]}…`" for name, path in gi.ACTIVE_CONFIGS.items())
        return "\n".join([
            f"**{self.outcome}** {self.facts[0]} {self.link}", "",
            *(["```text", *self.rows, "```", ""] if self.rows else []), *(f"- {fact}" for fact in self.facts[1:]), "",
            "| Check | Result |", "| --- | --- |", f"| `python3 {command}` | {result} |",
            f"| Config SHA-256 | {hashes} |", "", "No Windows or in-game test."])


def today():
    return f"{datetime.now(timezone.utc):%Y-%m-%d}"


def git(*args, cwd=None):
    """Give up on a stalled transfer and never wait for a credential prompt."""
    result = subprocess.run(["git", *map(str, args)], cwd=cwd or gi.REPO, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                            env={**os.environ, "GIT_TERMINAL_PROMPT": "0", "GIT_HTTP_LOW_SPEED_LIMIT": "1000",
                                 "GIT_HTTP_LOW_SPEED_TIME": "30"})
    if result.returncode:
        raise OSError(f"git {args[0]}: {result.stderr.decode('utf-8', 'replace').strip()}")
    return result.stdout


def live_head(url):
    return git("ls-remote", "--exit-code", url, "HEAD").split()[0].decode()


def fetch_commits(repo, url, *args):
    """Fetch into an empty repository. A filter leaves out content, which Git then reads on demand."""
    git("init", "-q", "--bare", repo)
    git("remote", "add", "origin", url, cwd=repo)
    git("fetch", "-q", "origin", *args, cwd=repo)


def committed(repo, commit):
    return datetime.fromtimestamp(int(git("log", "-1", "--format=%ct", commit, cwd=repo)), timezone.utc)


def read_upstream(manifest, head, repo):
    """Fetch the history without file contents, then read only the pinned files."""
    adopted, seen = manifest["upstream_adopted_commit"], manifest["upstream_commit"]
    fetch_commits(repo, UPSTREAM, "--filter=blob:none", adopted, seen, head)

    def text(*args):
        return git(*args, cwd=repo).decode("utf-8", "replace").strip()

    def blob(name, commit):
        path = reference.entries(manifest)[name]["path"]
        try:
            return text("rev-parse", "--verify", "-q", f"{commit}:{path}")
        except OSError:
            raise ValueError(f"OptimizationLock {commit[:7]} has no {path}") from None

    changed = [name for name in reference.entries(manifest)
               if name.startswith("upstream-") and blob(name, seen) != blob(name, head)]
    return Upstream(
        head=head, committed=committed(repo, head),
        commits=[tuple(line.split("\t", 1)) for line in
                 text("log", "--reverse", "--format=%H%x09%s", f"{seen}..{head}").splitlines()],
        files=[name for name in text("diff", "--name-only", "--no-renames", "-z", seen, head).split("\0") if name],
        rewritten=text("rev-list", "--count", f"{head}..{seen}") != "0",
        sha256={name: reference.digest(git("cat-file", "blob", blob(name, head), cwd=repo)) for name in changed},
        texts={commit: git("cat-file", "blob", blob(GAMEINFO, commit), cwd=repo) for commit in (adopted, seen, head)})


def listed(names, limit=8):
    return ", ".join(names[:limit]) + (f" and {len(names) - limit} more" if len(names) > limit else "")


def label(path):
    return path.removeprefix("ConVars/")


def decided():
    """Settings in the owner decision table, which upstream pulls keep, with the line of their row."""
    before, _, section = DECISIONS.read_text(encoding="utf-8").partition("\n## Owner decisions")
    rows = {name: f"docs/CONFIGS.md:{number}"
            for number, line in enumerate(section.partition("\n## ")[0].splitlines(), before.count("\n") + 2)
            if line.startswith("|") for name in re.findall("`([^`]+)`", line.split("|")[1])}
    if not rows:
        raise ValueError("docs/CONFIGS.md has no owner decision table")
    return rows


def state(source, data):
    """List every value of each path in file order, so repeated keys and disabled examples count."""
    result = {}
    try:
        for row in reference.pinned_rows(data.decode("utf-8")):
            result.setdefault(row["path"], []).append((row["active"], row["value"]))
    except ValueError as error:
        raise ValueError(f"{source}: {error}") from error
    return result


def on_main():
    """The settings on main tell a value this branch adopted from one that was already there."""
    try:
        ref = git("rev-parse", "--verify", "-q", "origin/main").decode().strip()
    except OSError:
        ref = "HEAD"  # A checkout without that remote.
    return {name: state(f"{name} on {ref[:7]}", git("show", f"{ref}:{path.relative_to(gi.REPO).as_posix()}"))
            for name, path in gi.ACTIVE_CONFIGS.items()}


def classify(adopted, seen, head, main, ours, kept):
    """Compare what upstream changed with both configs.

    A config that still has an upstream value could follow the change, so that needs a decision. Any other value is a
    local choice and stays. A setting in the owner decision table stays too, and must be restored if a merge moved it.
    """
    result = []
    for path in sorted({*adopted, *seen, *head}):
        base, old, new = adopted.get(path), seen.get(path), head.get(path)
        before, now = ({name: config.get(path) for name, config in configs.items()} for configs in (main, ours))
        taken = any(now[name] == new != before[name] for name in now)
        behind = [value for value in now.values() if value != new]
        if new == old == base or new == old and not (taken or behind):
            continue  # Upstream has the same value at each commit, or the configs got an earlier change before.
        if taken and label(path) in kept:
            status = "restore"
        elif label(path) not in kept and any(value in (old, base) for value in behind):
            status = "decide"
        else:
            status = "adopted" if taken else "keep ours" if behind else "in place"
        result.append(Change(path, status, new != old, old if new != old else base, new, before, now))
    return result


def unsettled(changes):
    """An earlier reviewed change can stay open in a comparison, but not when the adopted baseline moves."""
    adopting = any(change.status == "adopted" for change in changes)
    return [change for change in changes
            if change.status == "restore" or change.status == "decide" and (change.fresh or adopting)]


def shown(states):
    values = {name: show(value) for name, value in states.items()}
    return next(iter(values.values())) if len(set(values.values())) == 1 else ", ".join(
        f"{name} {value}" for name, value in values.items())


def verdict(manifest, upstream, changes):
    count, fresh = len(upstream.commits), sum(change.fresh for change in changes)
    since = (f"OptimizationLock main {upstream.head[:7]} ({upstream.committed:%Y-%m-%d}) adds {count} "
             f"commit{'s' * (count != 1)} to {manifest['upstream_commit'][:7]}.")
    if unsettled(changes):
        return f"DECIDE: {since} {len(unsettled(changes))} of {len(changes)} setting change(s) need a decision."
    if any(change.status == "adopted" for change in changes):
        return f"ADOPTED: {since} The configs have every upstream change that the owner decisions don't keep out."
    if fresh:
        return f"KEEP OURS: {since} It changes {fresh} setting(s), none to adopt."
    if GAMEINFO in upstream.sha256:
        return f"COMMENTS ONLY: {since} gameinfo.gi sets the same values. Nothing to adopt or record."
    return f"NO GAMEINFO CHANGE: {since} Nothing to adopt or record."


def draft_sync(manifest, upstream, changes):
    """Upstream commit messages stay out, they are not ours to publish."""
    seen, adopted, head = manifest["upstream_commit"][:7], manifest["upstream_adopted_commit"][:7], upstream.head[:7]
    commits = [sha[:7] for sha, _ in upstream.commits]
    same = [name for name in ("gameinfo.gi", "README.md", "LICENSE") if f"upstream-{name}" not in upstream.sha256]
    lines = {row["path"]: row["line"] for row in reference.inventory(gi.GI.read_text(encoding="utf-8"))[0]}
    taken = sorted((change for change in changes if change.status == "adopted"), key=lambda change: lines.get(change.path, 0))
    rows = [f"  line {lines.get(change.path, '--'):<5} {change.path.rsplit('/', 1)[-1]:<45} "
            f"{shown(change.main)}  ->  {show(change.new)}" for change in taken]
    facts = [f"Upstream main {upstream.head} ({upstream.committed:%Y-%m-%d}) adds "
             f"{' and '.join(commits) if len(commits) < 3 else f'{len(commits)} commits'} after {seen}.",
             f"Changed files: {listed(upstream.files)}."]
    if same:
        facts.append(f"Identical to {seen}: {', '.join(same)}.")
    if GAMEINFO in upstream.sha256 and not any(change.fresh for change in changes):
        facts.append("gameinfo.gi sets the same values. Only order, comments or formatting changed.")
    facts += [f"{'Kept' if change.status == 'keep ours' else 'Already set:'} {label(change.path)} {shown(change.ours)}, "
              f"upstream {show(change.old)} -> {show(change.new)}."
              for change in changes if change.fresh and change.status in ("keep ours", "in place")]
    facts += [f"Adopted baseline and comparison pin moved to {head}." if rows else
              f"Adopted baseline stays {adopted}, comparison pin moved to {head}.", "Valve capture not rechecked."]
    return Draft(
        f"Sync OptimizationLock main {head} into both configs" if rows else
        f"Compare OptimizationLock main {head}, no config change",
        f"OPTIMIZATIONLOCK MAIN {head.upper()} {'SYNC, BOTH CONFIGS' if rows else 'COMPARISON, NO CONFIG CHANGE'}",
        "Both configs change." if rows else "No config change.", rows, facts,
        f"[Upstream diff]({UPSTREAM}/compare/{manifest['upstream_commit']}...{upstream.head})")


def moved_pins(manifest, sha256, **fields):
    blocks = {block: {name: {**entry, "sha256": sha256.get(name, entry["sha256"])} for name, entry in manifest[block].items()}
              for block in ("files", "supplementary_evidence")}
    return {**manifest, **blocks, **fields}


def record(manifest, moved, draft):
    """Write the pins, regenerate, append the entry and validate. A failed regeneration restores the manifest.

    New pinned files are kept in a folder named after the pins, so the audits that need them run too.
    """
    original = reference.MANIFEST.read_bytes()
    steps, sources = [["utils/reference.py"]], []
    if reference.evidence_digest(moved) != reference.evidence_digest(manifest):
        folder = gi.CACHE / f"pins-{moved['valve_commit'][:7]}-{moved['upstream_commit'][:7]}"
        sources = ["--source-dir", folder.relative_to(gi.REPO).as_posix()]
        steps = [["utils/reference.py", "--download", sources[1]], ["utils/reference.py", "--refresh", *sources]]
    reference.MANIFEST.write_bytes(reference.dumps(moved).encode("utf-8"))
    for step in steps:
        status, output = validate.tool(*step)
        if status:
            reference.MANIFEST.write_bytes(original)
            raise ValueError(f"nothing recorded, {' '.join(step)} failed: {output}")
    history = gi.CHANGES.read_text(encoding="utf-8").rstrip("\n")
    gi.CHANGES.write_bytes(f"{history}\n\n{draft.entry()}\n".encode("utf-8"))
    status, output = validate.tool("utils/validate.py", *sources)
    command = " ".join(["utils/validate.py", *sources])
    gi.CACHE.mkdir(exist_ok=True)
    (gi.CACHE / "sync-pr.md").write_bytes(f"{draft.body(output.splitlines()[-1], command)}\n".encode("utf-8"))
    print(f"\nRecorded in sources.json and CHANGES.txt. Ran python3 {command}\n\n{output}\n\n"
          f"PR title: {draft.title}\nPR body:  utils/.cache/sync-pr.md"
          + ". Rerun that command after the fixes and update the result in it." * bool(status))
    return status


def check_valve(manifest):
    """Compare every pinned Valve file with the mirror head. Save and return a changed capture."""
    head, entries = live_head(VALVE), reference.entries(manifest)
    pin = f"{manifest['valve_commit'][:7]} (build {manifest['build']})"
    if head == manifest["valve_commit"]:
        print(f"VALVE UNCHANGED: the mirror head is still {pin}.")
        return None

    def read(name):
        try:
            with urllib.request.urlopen(reference.pinned_url({**manifest, "valve_commit": head}, name, "raw"),
                                        timeout=45) as response:
                return response.read()
        except urllib.error.HTTPError as error:
            if error.code == 404:
                return None  # A removed path is a finding, not a failed check.
            raise

    names = [name for name in entries if not name.startswith("upstream-")]
    with ThreadPoolExecutor(8) as pool:
        files = dict(zip(names, pool.map(read, names)))
    changed = [name for name, data in files.items() if data is None or reference.digest(data) != entries[name]["sha256"]]
    if not changed:
        print(f"VALVE UNCHANGED: mirror head {head[:7]} changes no pinned file since {pin}.")
        return None
    folder = gi.CACHE / f"valve-{head[:7]}"
    folder.mkdir(parents=True, exist_ok=True)
    for name, data in files.items():
        if data is not None:
            (folder / name).write_bytes(data)
    build = re.search(rb"^ClientVersion=(\d+)", files["steam.inf"] or b"", re.M)
    print(f"VALVE CHANGED: mirror head {head[:7]} is build {build[1].decode() if build else 'unknown'}, the pin is {pin}.")
    print(f"  Changed: {listed(changed)}")
    if missing := [name for name, data in files.items() if data is None]:
        print(f"  Missing from the mirror: {', '.join(missing)}")
    print(f"  Candidate files: {folder.relative_to(gi.REPO).as_posix()}")
    return Capture(head, files, changed)


def repin(manifest, capture):
    """Read everything a repin records from the capture. Judging what changed stays with the reviewer."""
    if missing := [name for name, data in capture.files.items() if data is None]:
        raise ValueError(f"nothing recorded, the mirror has no {', '.join(missing)}. Update the path in sources.json first")
    text = {name: capture.files[name].decode("utf-8") for name in ("steam.inf", "convars.txt", "commands.txt")}
    steam = reference.unique_keys(line.split("=", 1) for line in text["steam.inf"].splitlines() if "=" in line)
    # Count the headers without the parser. The refresh compares both, so a skipped record can't go unnoticed.
    counts = {name: sum(bool(line) and not line.startswith("\t") for line in text[name].splitlines())
              for name in ("commands.txt", "convars.txt")}
    with tempfile.TemporaryDirectory() as directory:
        fetch_commits(Path(directory) / "valve.git", VALVE, "--depth=1", "--filter=tree:0", capture.head)
        captured = f"{committed(Path(directory) / 'valve.git', capture.head):%Y-%m-%dT%H:%M:%SZ}"
    moved = moved_pins(
        manifest, {name: reference.digest(data) for name, data in capture.files.items()},
        valve_commit=capture.head, previous_valve_commit=manifest["valve_commit"], build=int(steam["ClientVersion"]),
        source_revision=steam["SourceRevision"], valve_capture_utc=captured, valve_checked=today(), registration_counts=counts)

    old = gi.parse_dump(reference.fetch_pinned(manifest, ["convars.txt"])["convars.txt"].decode("utf-8"))
    new = gi.parse_dump(text["convars.txt"])
    ours = {setting.name for path in gi.ACTIVE_CONFIGS.values() for setting in gi.settings(gi.read_lines(path))}
    affected = {"no longer registered": old.keys() - new.keys(), "newly registered": new.keys() - old.keys(),
                "registered differently": {name for name in old.keys() & new.keys() if old[name] != new[name]}}
    was = manifest["registration_counts"]
    facts = [f"Valve data moved from build {manifest['build']} ({manifest['valve_commit'][:7]}) to build {moved['build']}, "
             f"source revision {moved['source_revision']}, mirror commit {capture.head}, captured {captured}.",
             f"Changed pinned files: {listed(capture.changed)}.",
             f"ConVars {was['convars.txt']} -> {counts['convars.txt']}.",
             f"Commands {was['commands.txt']} -> {counts['commands.txt']}.",
             *(f"In our configs, {kind}: {', '.join(sorted(names & ours))}."
               for kind, names in affected.items() if names & ours),
             "Upstream not rechecked."]
    return record(manifest, moved, Draft(
        f"Repin Valve data to build {moved['build']}, no config change",
        f"VALVE DATA REPINNED TO BUILD {moved['build']}, NO CONFIG CHANGE", "No config change.", [], facts,
        f"[Mirror diff]({VALVE}/compare/{manifest['valve_commit']}...{capture.head})"))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--record", action="store_true", help="record a setting change or a repin, then run validate.py")
    parser.add_argument("--valve", action="store_true", help="first check the Valve mirror head")
    args = parser.parse_args()
    manifest = reference.load_json(reference.MANIFEST)
    reference.validate_manifest(manifest)
    if args.valve:
        capture = check_valve(manifest)
        if args.record:
            return repin(manifest, capture) if capture else 0
    adopted, seen, head = manifest["upstream_adopted_commit"], manifest["upstream_commit"], live_head(UPSTREAM)
    if head == seen:
        print(f"UP TO DATE: OptimizationLock main is still {seen[:7]}, the comparison pin. Nothing to record.")
        return 0
    with tempfile.TemporaryDirectory() as directory:
        upstream = read_upstream(manifest, head, Path(directory) / "upstream.git")
    kept = decided()
    changes = classify(*(state(f"OptimizationLock {commit[:7]}", upstream.texts[commit]) for commit in (adopted, seen, head)),
                       on_main(), {name: state(name, path.read_bytes()) for name, path in gi.ACTIVE_CONFIGS.items()}, kept)

    print(verdict(manifest, upstream, changes))
    if upstream.rewritten:
        print(f"  Upstream rewrote its history. {seen[:7]} is no longer an ancestor.")
    for sha, subject in upstream.commits[-12:]:
        print(f"  {sha[:7]}  {textwrap.shorten(subject, 100)}")
    print(f"  Files: {listed(upstream.files)}\n  Diff:  {UPSTREAM}/compare/{seen[:7]}...{head[:7]}")
    for change in changes:
        notes = [f"ours {shown(change.ours)}", kept.get(label(change.path)), None if change.fresh else "reviewed earlier"]
        print(f"  {change.status:<9}  {label(change.path):<45} {show(change.old)} -> {show(change.new)}   "
              + "   ".join(filter(None, notes)))

    if unsettled(changes):
        gi.CACHE.mkdir(exist_ok=True)
        files = [gi.CACHE / f"upstream-{commit[:7]}.gi" for commit in (adopted, head)]
        for file, commit in zip(files, (adopted, head)):  # CRLF would make every line conflict, so nothing would merge.
            file.write_bytes(upstream.texts[commit].replace(b"\r\n", b"\n"))
        print("\n" + "Nothing recorded. " * args.record + "To adopt, run both merges and check again. Then edit what is left "
              "by hand:\nput our value back for restore, take the upstream value for decide, which a conflict on a nearby line "
              "skips.\nTo decline a setting, add it to the owner decisions in docs/CONFIGS.md.")
        for path in gi.ACTIVE_CONFIGS.values():
            print("git merge-file --ours " + " ".join(file.relative_to(gi.REPO).as_posix() for file in (path, *files)))
        return int(args.record)
    if not any(change.fresh or change.status == "adopted" for change in changes):
        return 0  # A PR would have nothing to review.
    draft = draft_sync(manifest, upstream, changes)
    if not args.record:
        print(f"\n--- docs/CHANGES.txt\n{draft.entry()}\n\n--- PR title\n{draft.title}\n\n--- PR body\n{draft.body('run it')}")
        return 0
    return record(manifest, moved_pins(
        manifest, upstream.sha256, upstream_commit=head, upstream_checked=today(),
        upstream_commit_utc=f"{upstream.committed:%Y-%m-%dT%H:%M:%SZ}",
        upstream_adopted_commit=head if draft.rows else adopted), draft)


if __name__ == "__main__":
    gi.run_cli(main)
