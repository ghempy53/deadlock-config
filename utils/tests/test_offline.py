"""Regression cases for the evidence boundary and offline maintenance commands."""
import contextlib
import copy
import io
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check
import compare
import convars
import stock_diff
import gi
import nondefaults
import reference
import validate


class OfflineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = reference.load_json(reference.MANIFEST)
        cls.snapshot = reference.load_json(reference.SNAPSHOT)

    def test_unregistered_stock_matches_are_still_unknown(self):
        active = [nondefaults.Setting(n, k, v) for n, (k, v) in enumerate(
            [("custom", "1"), ("missing", "true"), ("extra", "10"), ("custom", "false"),
             ("custom", "2"), ("custom", "2.0")], 1)]
        dump = gi.parse_dump("custom 0 (archive)")
        parts = nondefaults.partition(active, dump, {"missing": ["1"], "custom": ["2"]})
        self.assertEqual([[s.line for s in group] for group in parts], [[1], [5, 6], [2, 3], [4]])

    def test_whole_stable_report_matches_the_assignment_inventory(self):
        from collections import Counter
        seen = Counter()
        for line, name in re.findall(r"^\| (\d+) \| `([^`]+)`", nondefaults.report(self.snapshot), re.M):
            seen[int(line), name] += 1
        expected = Counter()
        for item in gi.settings(gi.read_lines(nondefaults.STABLE)):
            if not item.active:
                continue
            record = self.snapshot["convars"].get(item.name)
            if not record or gi.normalize(record["default"]) != gi.normalize(item.value):
                expected[item.line, item.name] += 1
        self.assertEqual(expected, seen)

    def test_manifest_rejects_missing_files_outside_paths_and_bad_build(self):
        for mutate in ("missing", "../main/DumpSource2/convars.txt", "/convars.txt", "https://host/convars.txt",
                       "short", "swapped"):
            data = copy.deepcopy(self.manifest)
            if mutate == "missing":
                del data["supplementary_evidence"]["video_defaults_0.txt"]
            elif mutate == "swapped":
                extras = data["supplementary_evidence"]
                extras["video_defaults_1.txt"] = extras["video_defaults_0.txt"]
            elif mutate == "short":
                data["upstream_adopted_commit"] = "2358252"
            else:
                data["files"]["convars.txt"]["path"] = mutate
            with self.subTest(mutate=mutate), self.assertRaises(ValueError):
                reference.validate_manifest(data)
        with self.assertRaisesRegex(ValueError, "ServerVersion"):
            reference.check_build(self.manifest, self.snapshot["steam_inf"].replace("ServerVersion=", "Missing="))

    def test_moving_a_pin_rewrites_one_short_page(self):
        old, _ = reference.outputs(self.manifest, self.snapshot)
        for fields in (("upstream_commit", "upstream_commit_utc", "upstream_checked"),
                       ("valve_commit", "valve_capture_utc", "valve_checked", "build", "source_revision")):
            moved = {**self.manifest, **{field: "0" * 40 for field in fields}}
            new, _ = reference.outputs(moved, self.snapshot)
            changed = [path.name for path in old if old[path] != new[path]]
            with self.subTest(fields=fields):
                self.assertEqual(changed, ["sources.md"])
                page = reference.DATA / "generated/sources.md"
                lines = zip(old[page].splitlines(), new[page].splitlines())
                self.assertEqual(sum(a != b for a, b in lines), 1)
                self.assertEqual(reference.evidence_digest(moved), self.snapshot["sources_sha256"])

    def test_changed_source_bytes_require_a_refresh_but_shifted_lines_change_no_row(self):
        moved = copy.deepcopy(self.manifest)
        moved["files"]["upstream-gameinfo.gi"]["sha256"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "Pinned files changed"):
            reference.validate_snapshot(moved, self.snapshot)
        text = "GameInfo {\nConVars {\na 1\n// b 2\n}\n}"
        self.assertEqual(reference.pinned_rows(text), reference.pinned_rows("// new banner\n" + text))

    def test_guides_keep_dates_out_of_headings(self):
        """A dated heading changes its anchor at the next check and breaks every link to it."""
        date = re.compile(r"20\d\d|\b(January|February|March|April|June|July|August|September|October|November|December)\b")
        for path in (gi.REPO / "docs").glob("*.md"):
            dated = [line for line in path.read_text(encoding="utf-8").splitlines() if line.startswith("#") and date.search(line)]
            self.assertEqual(dated, [], path.name)

    def test_documented_commands_and_flags_exist(self):
        """Recipes, guides, permissions and the workflow hold exact commands, so a renamed script or flag has to fail here."""
        shared = (gi.REPO / "utils/gi.py").read_text(encoding="utf-8")  # Defines --config for every script.
        guides = [gi.REPO / "AGENTS.md", gi.REPO / "utils/README.md", gi.REPO / ".claude/settings.json",
                  gi.REPO / ".github/workflows/validate.yml", *(gi.REPO / "docs").glob("*.md"),
                  *(gi.REPO / ".agents/skills").glob("*/SKILL.md")]
        for path in guides:
            for script, options in re.findall(r"python3 (utils/\w+\.py)([^`\n]*)", path.read_text(encoding="utf-8")):
                source = shared + (gi.REPO / script).read_text(encoding="utf-8")
                unknown = [flag for flag in re.findall(r"--[\w-]+", options) if f'"{flag}"' not in source]
                self.assertEqual(unknown, [], f"{path.relative_to(gi.REPO)}: {script}{options}")

    def test_both_agents_share_every_skill(self):
        """A checkout without symlinks holds the target as text."""
        source, links = gi.REPO / ".agents/skills", gi.REPO / ".claude/skills"
        names = sorted(path.name for path in source.iterdir())
        self.assertEqual(sorted(path.name for path in links.iterdir()), names)
        rules = (gi.REPO / "AGENTS.md").read_text(encoding="utf-8")
        for name in names:
            link = links / name
            self.assertTrue(link.is_symlink() or link.is_file(), f"{name} is a second copy, link .claude/skills to .agents/skills")
            target = os.readlink(link) if link.is_symlink() else link.read_text(encoding="utf-8")
            self.assertEqual(target, f"../../.agents/skills/{name}")
            self.assertIn(f"\nname: {name}\n", (source / name / "SKILL.md").read_text(encoding="utf-8"))
            self.assertIn(f".agents/skills/{name}/SKILL.md", rules)

    def test_urls_derive_from_the_pin_and_quote_the_path(self):
        self.assertEqual(reference.pinned_url(self.manifest, "upstream-gameinfo.gi", "raw"),
                         gi.UPSTREAM_RAW.format(ref=self.manifest["upstream_commit"]))
        self.assertEqual(reference.pinned_url(self.manifest, "convars.txt", "raw"),
                         gi.VALVE_RAW.format(ref=self.manifest["valve_commit"], path=gi.VALVE_CONVARS))

    def test_snapshot_cannot_lose_registration_or_source(self):
        for key in ("stock", "upstream", "convars", "commands", "blocked", "unregistered"):
            with self.subTest(key=key), self.assertRaises(ValueError):
                reference.validate_snapshot(self.manifest, {**self.snapshot, key: {}})

    def test_stock_metadata_alone_cannot_pass_as_direct_assignments(self):
        rows = reference.inventory('GameInfo { ConVars { rate { min 20 } Empty {} } }')[0]
        self.assertFalse(any(map(reference.direct_scalar, rows)))
        with self.assertRaisesRegex(ValueError, "Missing stock"):
            reference.validate_snapshot(self.manifest, {**self.snapshot, "stock": rows})

    def test_duplicate_json_keys_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "duplicate.json"
            path.write_text('{"setting": {"default": 1, "default": 0}}', encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Duplicate JSON key"):
                reference.load_json(path)

    def test_lookup_selects_exact_paths_and_never_guesses_a_missing_name(self):
        pages, coverage = reference.outputs(self.manifest, self.snapshot)
        with contextlib.redirect_stdout(io.StringIO()) as out:
            reference.lookup("fps_max", self.manifest, coverage, pages)
        self.assertIn("## `ConVars/fps_max`", out.getvalue())
        self.assertNotIn("## `ConVars/fps_max_ui`", out.getvalue())
        file, number = re.search(r"annotation in (\S+):(\d+)\n", out.getvalue()).groups()
        self.assertEqual((gi.REPO / file).read_text(encoding="utf-8").splitlines()[int(number) - 1], '  "ConVars/fps_max": {')
        with contextlib.redirect_stdout(io.StringIO()) as out:
            reference.lookup("rate", self.manifest, coverage, pages)
        self.assertIn("## `ConVars/rate/min`", out.getvalue())
        with self.assertRaisesRegex(ValueError, "project inventory"):
            reference.lookup("made_up_missing_example", self.manifest, coverage, pages)

    def test_annotation_errors_name_the_setting_and_what_to_add(self):
        with tempfile.TemporaryDirectory() as tmp:
            for file in reference.annotation_files():
                data = reference.load_json(file)
                if record := data.pop("ConVars/fps_max", None):
                    data["ConVars/made_up"] = record
                (Path(tmp) / file.name).write_text(json.dumps(data), encoding="utf-8")
            with patch.object(reference, "DATA", Path(tmp)), self.assertRaises(ValueError) as error:
                reference.outputs(self.manifest, self.snapshot)
        self.assertRegex(str(error.exception), r"Add ConVars/fps_max with .*test_status.* Remove ConVars/made_up\.$")

    def test_empty_section_order_within_one_line(self):
        rows, _ = reference.inventory('GameInfo { ConVars { a 1 } Empty {} tail 3 }')
        self.assertEqual([r["path"] for r in rows], ["ConVars/a", "Empty", "tail"])

    def test_empty_paths_never_select_network_or_skip_verification(self):
        cases = [(convars, "--dump", "", "audit"), (stock_diff, "--stock", ""),
                 (compare, "--defaults", "--dump", ""), (reference, "--refresh", "--source-dir", ""),
                 (reference, "--check", "--source-dir", ""), (reference, "--download", ""),
                 (validate, "--source-dir", ""),
                 (nondefaults, "--check", "--stock", "", "--dump", "")]
        for module, *args in cases:
            with self.subTest(module=module, args=args), patch.object(sys, "argv", ["test", *args]), \
                    patch("urllib.request.urlopen", side_effect=AssertionError("unexpected fetch")), \
                    contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as failure:
                module.main()
            self.assertEqual(failure.exception.code, 2)

    def test_quotes_are_prose_unless_they_hold_a_disabled_value_or_default(self):
        for line in ('a "1" // default: "0" | plain text', 'a "1" // plain text [def: "0"]', 'a "1"',
                     '// a "1" // default: "0" | plain text', '// a "1"', "a 1 // it's fine"):
            self.assertIsNone(check.quoted_prose(line), line)
        for line in ('a "1" // default: "0" | says "x"', '// a "1" // default: "0" | says "x"',
                     '// see "x" for details', '// 1 gives "x" "y"'):
            self.assertIn('"x"', check.quoted_prose(line) or "", line)

    def test_warnings_are_counted_by_default_and_listed_on_request(self):
        for args, expected in (([], ["error: broken", "1 error(s), 2 warning(s) (--verbose lists them)"]),
                               (["--verbose"], ["warning: one", "warning: two", "error: broken",
                                                "1 error(s), 2 warning(s)"])):
            with patch.object(sys, "argv", ["check.py", "--config", "stable", *args]), \
                    patch.object(check, "run", return_value=(["broken"], ["one", "two"], 0)), \
                    contextlib.redirect_stdout(io.StringIO()) as out:
                self.assertEqual(check.main(), 1)
            self.assertEqual(out.getvalue().splitlines(), expected)

    def test_changelog_rejects_prose_and_does_not_guess_among_duplicates(self):
        lines = ['GameInfo {', 'ConVars {', 'other 1 // target', 'target 1', '// target 2', '}', '}']
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "changes.txt"
            path.write_text("  line 3   target   1 -> 2\n", encoding="utf-8")
            errors = []
            with patch.object(gi, "CHANGES", path), patch.object(check, "head_line_map", return_value={}):
                self.assertEqual(check.check_changes(lines, errors, True), 0)
                self.assertIn("ambiguous", errors[0])
                del lines[4]
                self.assertEqual(check.check_changes(lines, [], True), 1)
            self.assertIn("line 4   target", path.read_text(encoding="utf-8"))

    def test_local_link_targets_fragments_and_line_numbers(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root / "README.md").write_text("# Start here\n[x](#start-here) [y](AGENTS.md#missing) "
                                            "[z](missing.md) [l](file.gi#L2)", encoding="utf-8")
            (root / "AGENTS.md").write_text("[l](file.gi#L1)", encoding="utf-8")
            (root / "file.gi").write_text("one line", encoding="utf-8")
            self.assertEqual(len(list(validate.broken_links(root))), 3)
