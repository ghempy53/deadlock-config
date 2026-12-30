#!/usr/bin/env python3
"""Run every repository check offline. Exit 0 unless a check breaks or reports a finding outside the baseline.

    python3 utils/validate.py                      structure, generated output, tests and links
    python3 utils/validate.py --source-dir DIR     also verify the pinned inputs, then audit ConVars and stock
    python3 utils/validate.py --update-baseline    accept the current findings; review and explain the diff

known-findings.txt lists accepted diagnostics, one line per occurrence. Errors from check.py, config hashes missing
from CONFIGS.md, stale output, failed tests and broken links always fail. They cannot be accepted.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from functools import lru_cache
import hashlib
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote

import gi

BASELINE = Path(__file__).with_name("known-findings.txt")
HEADER = """\
# Accepted findings on the current configs. Written by validate.py --update-baseline, don't edit by hand.
# One line per occurrence: config, check, level, text. Search by setting name instead of reading it through.
"""
FINDING = re.compile(r"(error|warn)(?:ing)?:?\s+(?:(\w+)-config[\\/])?(?:gameinfo\.gi(?::\d+)?:?\s+)?(.+)")


def findings(check, output):
    """Map (check, config, level, text) to the printed lines.

    The text drops line numbers and trailing explanations, so shifted lines and reworded advice are not new findings.
    Each changed entry inside a differing section counts, or an edit to a section that already differs from stock
    would stay hidden. The parsed totals must match the tool's own summary.
    """
    found, parent, config, sections = defaultdict(list), None, "-", 0
    parsed, reported, summaries = Counter(), Counter(), 0
    for line in output.splitlines():
        if match := re.match(r"Config: (\w+)-config", line):
            config, sections = match[1], sections + 1
        elif match := FINDING.fullmatch(line):
            level, named, text = match.groups()
            text = re.split(r"[;.] ", re.sub(r" \(lines? [\d, ]+\)", "", text))[0]
            parent = (check, named or config, level, text)
            parsed[level] += 1
            found[parent].append(line)
        elif parent and (match := re.fullmatch(r" {9}([-+].*)", line)):
            found[(*parent[:3], f"{parent[3]} {match[1]}")].append(line)
        elif match := re.match(r"(\d+) error\(s\), (\d+) warning\(s\)", line):
            reported.update(error=int(match[1]), warn=int(match[2]))
            summaries += 1
    if summaries != max(sections, 1) or any(parsed[level] != reported[level] for level in ("error", "warn")):
        raise ValueError(f"{check}: incomplete or unrecognized output")
    return found


def load_baseline(path):
    known = Counter()
    for line in path.read_text(encoding="utf-8").splitlines():
        if line and not line.startswith("#"):
            configs, check, level, text = line.split(None, 3)
            for config in gi.ACTIVE_CONFIGS if configs == "both" else (configs,):
                known[check, config, level, text] += 1
    return known


def save_baseline(path, known):
    """Fold findings shared by both configs into one line."""
    rows = []
    for check, level, text in sorted({(check, level, text) for check, _, level, text in known}):
        counts = {config: known[check, config, level, text] for config in gi.ACTIVE_CONFIGS}
        shared = min(counts.values())
        for configs, count in (("both", shared), *((config, n - shared) for config, n in counts.items())):
            rows += [f"{configs:<12} {check:<7} {level:<5} {text}\n"] * count
    path.write_bytes((HEADER + "".join(rows)).encode("utf-8"))


@lru_cache(None)
def anchors(path):
    text = path.read_text(encoding="utf-8")
    result = set(re.findall(r'<a id="([^"]+)"', text))
    for heading in re.findall(r"^#+ (.+)$", text, re.MULTILINE):
        result.add(re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-"))
    return result


def broken_links(root):
    """Check the local inline links, explicit anchors and line numbers used in these docs."""
    anchors.cache_clear()
    line_counts = {}
    files = [root / "README.md", root / "AGENTS.md"]
    for folder in ("docs", "utils", ".claude", ".agents"):
        files.extend(sorted((root / folder).rglob("*.md")))
    for source in files:
        for n, line in enumerate(source.read_text(encoding="utf-8").splitlines(), 1):
            for link in re.findall(r"\]\(([^)]+)\)", line):
                if link.startswith(("https://", "http://", "mailto:")):
                    continue
                file, _, fragment = unquote(link).partition("#")
                target = (source.parent / file).resolve() if file else source
                if not target.is_relative_to(root) or not target.exists():
                    valid = False
                elif not fragment:
                    continue
                elif target.suffix == ".md":
                    valid = fragment in anchors(target)
                else:
                    number = re.fullmatch(r"L(\d+)", fragment)
                    if number and target.is_file() and target not in line_counts:
                        line_counts[target] = len(gi.read_lines(target))
                    valid = number and 1 <= int(number[1]) <= line_counts.get(target, 0)
                if not valid:
                    yield f"{source.relative_to(root)}:{n}: broken link {link}"


def missing_hashes(document):
    """Rows the status document lacks. Catches an accidental config edit and a forgotten hash update."""
    for name, path in gi.ACTIVE_CONFIGS.items():
        row = f"| {name.capitalize()} | `{hashlib.sha256(path.read_bytes()).hexdigest()}` |"
        if row not in document:
            yield f"docs/CONFIGS.md has no row {row}"


def first_failure(output):
    """Name every failed unit test, but show only the first traceback. One bad edit often breaks many tests."""
    blocks = output.split("=" * 70 + "\n")[1:]
    return "\n".join([blocks[0].rstrip(), *(block.split("\n", 1)[0] for block in blocks[1:])]) if blocks else output


def tool(*command):
    result = subprocess.run([sys.executable, "-X", "utf8", "-B", *map(str, command)], cwd=gi.REPO,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf-8")
    return result.returncode, result.stdout.rstrip()


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--source-dir", type=gi.nonempty, help="include raw hash, snapshot, ConVar and stock checks")
    parser.add_argument("--update-baseline", action="store_true", help="accept the findings of the checks that ran")
    parser.add_argument("--verbose", action="store_true", help="print the full output of every check")
    args = parser.parse_args()
    src = Path(args.source_dir).resolve() if args.source_dir else None
    failed, current, compared = [], {}, set()

    def report(name, passed, detail, output=""):
        print(f"{'ok' if passed else 'FAIL':<5} {name}: {detail}")
        if output and (args.verbose or not passed):
            print(output)
        if not passed:
            failed.append(name)

    def diagnose(check, *command, accept_errors=True):
        """Collect findings to compare. A crash or an unacceptable error fails here and leaves the baseline alone."""
        status, output = tool(*command)
        try:
            found = findings(check, output)
        except ValueError as problem:
            return report(command[0], False, problem, output)
        errors = [line for (_, _, level, _), lines in found.items() if level == "error" for line in lines]
        if status != bool(errors):
            return report(command[0], False, f"unexpected exit status {status}", output)
        if errors and not accept_errors:
            return report(command[0], False, f"{len(errors)} error(s)", "\n".join(errors))
        compared.add(check)
        current.update(found)
        report(command[0], True, f"{sum(map(len, found.values()))} finding(s)", output)

    for name, path in gi.ACTIVE_CONFIGS.items():
        try:
            gi.gameinfo_root(path.read_text(encoding="utf-8"))
        except ValueError as problem:
            print(f"FAIL: {name} config: {problem}. Every other check reads the configs, so fix this first.")
            return 1
    missing = list(missing_hashes((gi.REPO / "docs/CONFIGS.md").read_text(encoding="utf-8")))
    report("config hashes", not missing, "stale" if missing else "match docs/CONFIGS.md", "\n".join(missing))
    diagnose("check", "utils/check.py", "--config", "both", "--verbose", accept_errors=False)
    status, output = tool("utils/compare.py")
    same = output.endswith("No differences.")
    report("utils/compare.py", not status, "stable and experimental declare " + ("the same" if same else "different") + " settings", output)
    status, output = tool("utils/reference.py", "--check", *(("--source-dir", src) if src else ()))
    outdated = output.startswith("Stale generated output")
    report("utils/reference.py --check", not status, "generated output current" if not status else
           "regenerate with python3 utils/reference.py" if outdated else "failed", output)
    if src and (outdated or not status):  # The sources are verified before the outputs are compared.
        diagnose("convars", "utils/convars.py", "--config", "both", "--dump", src / "convars.txt", "audit", "--pins")
        diagnose("stock", "utils/stock_diff.py", "--config", "both", "--stock", src / "stock-gameinfo.gi")
    else:
        print("skip  ConVar and stock audits: " + ("source verification failed" if src else
              "need --source-dir DIR, filled by python3 utils/reference.py --download DIR"))
    status, output = tool("-m", "unittest", "discover", "-s", "utils/tests")
    count = re.search(r"^Ran \d+ tests?", output, re.MULTILINE)
    report("unit tests", bool(count) and not status, count[0] if count else "did not run",
           output if args.verbose else first_failure(output))
    problems = list(broken_links(gi.REPO))
    report("local links", not problems, f"{len(problems)} broken" if problems else "resolved", "\n".join(problems))

    known = load_baseline(BASELINE)
    counts = Counter({key: len(lines) for key, lines in current.items()})
    expected = Counter({key: count for key, count in known.items() if key[0] in compared})
    new, resolved = counts - expected, expected - counts
    for key in sorted(new):
        note = f" ({expected[key]} of {counts[key]} already accepted)" if expected[key] else ""
        for line in current[key]:
            print(f"{'accepted' if args.update_baseline else 'NEW'}  {key[1]} {key[0]}: {line.strip()}{note}")
    for check, config, level, text in sorted(resolved):
        print(f"resolved  {config} {check}: {level} {text}")
    if args.update_baseline:
        save_baseline(BASELINE, known - expected + counts)
        print(f"{BASELINE.name}: {sum(new.values())} accepted, {sum(resolved.values())} dropped")
    elif new:
        failed.append(f"{sum(new.values())} new finding(s)")
    elif resolved:
        print("Drop resolved findings with --update-baseline.")
    print(("FAIL: " + ", ".join(failed) if failed else "PASS") + ("" if src else " (audits skipped)"))
    return int(bool(failed))


if __name__ == "__main__":
    sys.exit(main())
