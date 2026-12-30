"""The findings baseline: what counts as new, and what can never be accepted."""
import contextlib
import io
from collections import Counter
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import validate

CHECK = """\
warning: stable-config/gameinfo.gi: a is set 2 times (lines 3, 9); runtime precedence unverified
warning: experimental-config/gameinfo.gi: a is set 2 times (lines 3, 9); runtime precedence unverified
warning: experimental-config/gameinfo.gi:7: b has no [def: X] tag
0 error(s), 3 warning(s)"""
STOCK = """\
Config: stable-config/gameinfo.gi
warn   ConVars c: stock ['1'], ours '0.5' (line 4)
0 error(s), 1 warning(s)
Config: experimental-config/gameinfo.gi
error  section RenderSystem differs from stock:
          RenderSystem {
         -RenderSystem/Pool = '32'
         +RenderSystem/Pool = '128'
info   ConVars fps_max: stock ['400'], ours '0' (line 5)
1 error(s), 0 warning(s)"""


def counted(check, output):
    return Counter({key: len(lines) for key, lines in validate.findings(check, output).items()})


class FindingTests(unittest.TestCase):
    def test_identity_ignores_lines_and_advice_but_keeps_values(self):
        shifted = CHECK.replace("lines 3, 9", "lines 4, 10").replace("gi:7:", "gi:8:").replace("unverified", "unknown")
        self.assertEqual(counted("check", CHECK), counted("check", shifted))
        self.assertIn(("check", "experimental", "warn", "b has no [def: X] tag"), counted("check", CHECK))
        self.assertIn(("stock", "stable", "warn", "ConVars c: stock ['1'], ours '0.5'"), counted("stock", STOCK))
        self.assertNotEqual(counted("check", CHECK), counted("check", CHECK.replace("2 times", "3 times")))

    def test_each_changed_entry_in_a_differing_section_counts(self):
        new = counted("stock", STOCK.replace("'128'", "'256'")) - counted("stock", STOCK)
        self.assertEqual(list(new), [("stock", "experimental", "error", "section RenderSystem differs from stock: "
                                      "+RenderSystem/Pool = '256'")])

    def test_truncated_output_is_never_a_clean_result(self):
        for text in ("", "Traceback (most recent call last):", CHECK.rsplit("\n", 1)[0], CHECK.split("\n", 1)[1],
                     STOCK.rsplit("\n", 1)[0]):
            with self.subTest(text=text), self.assertRaises(ValueError):
                validate.findings("check", text)

    def test_file_folds_shared_findings_and_keeps_occurrences(self):
        known = counted("check", CHECK) + counted("stock", STOCK)
        known["check", "stable", "warn", "a is set 2 times"] += 1
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "known.txt"
            validate.save_baseline(path, known)
            self.assertEqual(validate.load_baseline(path), known)
            rows = [line.split(None, 3) for line in path.read_text(encoding="utf-8").splitlines() if line[0] != "#"]
        self.assertEqual([row[0] for row in rows if row[3] == "a is set 2 times"], ["both", "stable"])


class RunTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.baseline = Path(directory.name) / "known.txt"
        validate.save_baseline(self.baseline, counted("check", CHECK) + counted("stock", STOCK))
        self.outputs = {"utils/check.py": (0, CHECK), "utils/stock_diff.py": (1, STOCK), "utils/compare.py": (0, ""),
                        "utils/convars.py": (0, "0 error(s), 0 warning(s)"), "utils/reference.py": (0, "current"),
                        "-m": (0, "Ran 1 test")}

    def run_main(self, *args):
        with patch.object(sys, "argv", ["validate.py", *args]), patch.object(validate, "BASELINE", self.baseline), \
                patch.object(validate, "tool", side_effect=lambda name, *_: self.outputs[name]), \
                patch.object(validate, "broken_links", return_value=[]), \
                patch.object(validate, "missing_hashes", return_value=[]), \
                contextlib.redirect_stdout(io.StringIO()) as out:
            return validate.main(), out.getvalue()

    def test_known_findings_pass_and_only_new_ones_are_listed(self):
        status, output = self.run_main("--source-dir", "x")
        self.assertEqual((status, output.splitlines()[-1]), (0, "PASS"))
        self.assertNotIn("is set 2 times", output)
        self.outputs["utils/check.py"] = 0, CHECK.replace("0 error(s), 3", "warning: stable-config/gameinfo.gi:5: "
                                                          "new has no [def: X] tag\n0 error(s), 4")
        status, output = self.run_main("--source-dir", "x")
        self.assertEqual((status, output.splitlines()[-1]), (1, "FAIL: 1 new finding(s)"))
        self.assertIn("gameinfo.gi:5: new has no [def: X] tag", output)
        self.assertNotIn("is set 2 times", output)

    def test_offline_update_accepts_and_drops_without_touching_skipped_audits(self):
        stock = {key: n for key, n in validate.load_baseline(self.baseline).items() if key[0] == "stock"}
        self.outputs["utils/check.py"] = 0, CHECK.replace("b has no", "renamed has no")
        status, output = self.run_main()
        self.assertEqual((status, output.splitlines()[-1]), (1, "FAIL: 1 new finding(s) (audits skipped)"))
        self.assertIn("resolved  experimental check: warn b has no [def: X] tag", output)
        self.assertEqual(self.run_main("--update-baseline")[0], 0)
        self.assertEqual(self.run_main()[0], 0)
        known = validate.load_baseline(self.baseline)
        self.assertEqual({key: n for key, n in known.items() if key[0] == "stock"}, stock)
        self.assertEqual({key: n for key, n in known.items() if key[0] == "check"},
                         counted("check", self.outputs["utils/check.py"][1]))

    def test_resolved_findings_alone_pass(self):
        self.outputs["utils/check.py"] = 0, "0 error(s), 0 warning(s)"
        status, output = self.run_main()
        self.assertEqual(status, 0)
        self.assertEqual(sum(line.startswith("resolved") for line in output.splitlines()), 3)

    def test_broken_checks_cannot_be_accepted_and_leave_the_baseline_alone(self):
        before = self.baseline.read_bytes()
        for name, result in (("utils/check.py", (1, "error: odd number of double quotes\n1 error(s), 0 warning(s)")),
                             ("utils/check.py", (1, "Traceback (most recent call last):")),
                             ("utils/check.py", (2, CHECK)), ("utils/reference.py", (1, "error: SHA-256 mismatch")),
                             ("-m", (1, "Ran 1 test")), ("-m", (0, "")), ("utils/compare.py", (2, "error"))):
            with self.subTest(name=name, result=result), patch.dict(self.outputs, {name: result}):
                self.assertEqual(self.run_main("--source-dir", "x", "--update-baseline")[0], 1)
                self.assertEqual(self.baseline.read_bytes(), before)

    def test_stale_output_fails_without_hiding_the_audits(self):
        self.outputs["utils/reference.py"] = 1, "Stale generated output: page.md"
        self.outputs["utils/stock_diff.py"] = 1, STOCK.replace("'128'", "'256'")
        status, output = self.run_main("--source-dir", "x")
        self.assertEqual(status, 1)
        self.assertIn("+RenderSystem/Pool = '256'", output)

    def test_only_the_first_failing_test_is_shown_in_full(self):
        line = "=" * 70 + "\n"
        output = f"FF\n{line}FAIL: one\ntrace one\n{line}FAIL: two\ntrace two\nRan 2 tests"
        self.assertEqual(validate.first_failure(output), "FAIL: one\ntrace one\nFAIL: two")


if __name__ == "__main__":
    unittest.main()
