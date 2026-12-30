#!/usr/bin/env python3
"""Run repository checks offline. Keep diagnostic failures visible and run all independent checks."""
from __future__ import annotations

import argparse
from functools import lru_cache
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote

import gi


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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-dir", type=gi.nonempty, help="include raw hash, snapshot, ConVar and stock checks")
    parser.add_argument("--verbose", action="store_true", help="include full validator output")
    args = parser.parse_args()
    src = Path(args.source_dir).resolve() if args.source_dir else None
    failed = []

    def run(*command, diagnostics=False):
        result = subprocess.run([sys.executable, "-X", "utf8", "-B", *command], cwd=gi.REPO, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, encoding="utf-8")
        print(f"[{result.returncode}] {' '.join(map(str, command))}")
        if result.returncode:
            failed.append("unit tests" if command[0] == "-m" else command[0])
        if args.verbose or not diagnostics or "error(s)" not in result.stdout or result.returncode not in (0, 1):
            print(result.stdout.rstrip())
        else:
            for line in result.stdout.splitlines():
                if line.startswith(("error", "Config:")) or "error(s)" in line:
                    print(line)
        return result.returncode

    detail = ("--verbose",) if args.verbose else ()
    run("utils/check.py", "--config", "both", *detail, diagnostics=True)
    run("utils/check.py", "--config", "both", "--strict-duplicates", *detail, diagnostics=True)
    run("utils/compare.py")
    status = run("utils/reference.py", "--check", *(("--source-dir", src) if src else ()))
    if src and not status:
        run("utils/convars.py", "--config", "both", "--dump", src / "convars.txt", "audit", "--pins", diagnostics=True)
        run("utils/stock_diff.py", "--config", "both", "--stock", src / "stock-gameinfo.gi", diagnostics=True)
    else:
        print("Raw ConVar and stock audits skipped. " + ("Reference verification failed." if src else "Supply --source-dir."))
    run("-m", "unittest", "discover", "-s", "utils/tests")
    problems = list(broken_links(gi.REPO))
    if problems:
        print(*problems, sep="\n")
        failed.append("local links")
    else:
        print("Local Markdown links passed.")
    if failed:
        print("Nonzero checks (compare named findings against baseline): " + ", ".join(failed))
    return int(bool(failed))


if __name__ == "__main__":
    sys.exit(main())
