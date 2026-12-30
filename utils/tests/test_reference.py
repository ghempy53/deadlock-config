"""Coverage invariants for the full reference, including non-ConVar examples."""
import contextlib
import hashlib
import io
import json
from pathlib import Path
import re
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import gi
import reference


class ReferenceTests(unittest.TestCase):
    def test_active_inventory_equals_ast_without_collapsing_lists(self):
        for file in reference.CONFIGS.values():
            with self.subTest(file=file):
                text = file.read_text(encoding="utf-8")
                rows, _ = reference.inventory(text)
                actual = [(r["path"], r["value"], r["line"]) for r in rows
                          if r["active"] and r["kind"] == "scalar"]
                expected = [("/".join(p), v, line) for p, v, line in gi.flatten(gi.gameinfo_root(text))]
                self.assertEqual(expected, actual)

    def test_disabled_context_empty_sections_and_nonsetting_comments(self):
        rows, sections = reference.inventory('''GameInfo
{
    Empty {}
    NetworkSystem
    {
        // FakeReorderPct 0.05
        // This is explanatory prose
        FakeReorderPct "0"
    }
    ConVars
    {
        // example true
        range { min "0" default "2" max "3" }
        // range is not a scalar setting
    }
}''')
        disabled = [(r["path"], r["value"]) for r in rows if not r["active"]]
        self.assertEqual(disabled, [("NetworkSystem/FakeReorderPct", "0.05"), ("ConVars/example", "true")])
        self.assertEqual([r["path"] for r in rows if r["kind"] == "empty section"], ["Empty"])
        self.assertIn({"path": "ConVars/range", "line": 13}, sections)

    def test_disabled_note_names_where_the_example_exists(self):
        disabled = {"active": False}
        both = reference.applicability(None, "ConVars/x", [[disabled], [disabled]])
        stable_only = reference.applicability(None, "ConVars/x", [[disabled], []])
        self.assertIn("Disabled in both current files", both)
        self.assertIn("Disabled in stable; not present in the other file", stable_only)
        self.assertNotIn("both current files", stable_only)

    def test_generated_caveats_are_not_restated_by_annotations(self):
        manifest = json.loads(reference.MANIFEST.read_text(encoding="utf-8"))
        snapshot = json.loads(reference.SNAPSHOT.read_text(encoding="utf-8"))
        pages, _ = reference.outputs(manifest, snapshot)
        topics = [r"[Cc]heat/development", r"[Rr]eplicated", r"[Rr]estart", r"[Aa]rchive", r"gameinfo_cannot_override",
                  r"[Cc]lient(-module)? registration", r"game/server module", r"[Aa]bsent"]
        for page, text in pages.items():
            for line in text.splitlines():
                if line.startswith("**Applicability"):
                    for topic in topics:
                        with self.subTest(page=page.name, topic=topic):
                            self.assertLessEqual(len(re.findall(topic, line)), 1, line)

    def test_direct_settings_ignore_numbered_prose_and_agree_with_inventory(self):
        sample = 'GameInfo {\nConVars {\n// Option 4 reportedly wrote auto_threads\n// real 4 // example\n}\n}'
        self.assertEqual([s.name for s in gi.settings(sample.splitlines())], ["real"])
        for text in [sample] + [file.read_text(encoding="utf-8") for file in reference.CONFIGS.values()]:
            rows, _ = reference.inventory(text)
            actual = [(s.name, s.value, s.active, s.line) for s in gi.settings(text.splitlines())]
            expected = [(r["path"].split("/")[1], r["value"], r["active"], r["line"]) for r in rows
                        if r["path"].startswith("ConVars/") and r["path"].count("/") == 1]
            self.assertEqual(actual, expected)

    def test_assessment_requires_evidence_for_the_route(self):
        cv = {"default": "1", "flags": ["cheat"], "min": "0", "max": "2", "description": ""}
        snapshot = {"convars": {"x": cv}}

        def assess(*values, stock=False, observed=None):
            rows = [{"active": True, "value": v} for v in values]
            return reference.classify("ConVars/x", rows, snapshot, stock, observed)

        self.assertEqual(assess("1"), "unresolved")
        self.assertEqual(assess("1", observed="true"), "unresolved")  # also the default
        self.assertEqual(assess("0", observed="false"), "conditionally effective")
        self.assertEqual(assess("0", observed="true"), "unresolved")
        self.assertEqual(assess("1", "true", stock=True), "conditionally effective")
        self.assertEqual(assess("0", "1", stock=True), "unresolved")
        self.assertEqual(assess("3", stock=True), "unresolved")
        cv["flags"].append("gameinfo_cannot_override")
        self.assertEqual(assess("1", stock=True), "blocked through gameinfo")
        disabled = [{"active": False, "value": "1"}]
        self.assertEqual(reference.classify("ConVars/x", disabled, snapshot, True), "disabled")
        self.assertEqual(reference.classify("ConVars/y", [{"active": True, "value": "1"}],
                                            snapshot, True), "unresolved")

    def test_occurrence_assessments_and_command_evidence(self):
        manifest = json.loads(reference.MANIFEST.read_text(encoding="utf-8"))
        snapshot = json.loads(reference.SNAPSHOT.read_text(encoding="utf-8"))
        pages, coverage = reference.outputs(manifest, snapshot)
        self.assertEqual(len(snapshot["blocked"]), snapshot["blocked_total"])
        for name, cv in snapshot["convars"].items():
            self.assertEqual(name in snapshot["blocked"], "gameinfo_cannot_override" in cv["flags"])
        for variant in reference.CONFIGS:
            counts = coverage["counts"][variant]
            self.assertEqual(sum(counts["active_direct_assessments"].values()), counts["active_direct_names"])
        for r in coverage["inventory"]:
            self.assertEqual(r["assessment"] == "disabled", not r["active"])
        for name in snapshot["commands"].keys() - snapshot["convars"].keys():
            path = "ConVars/" + name
            page = pages[reference.DATA / "generated" / (reference.group(path) + ".md")]
            section = page.split(f"## `{path}`", 1)[1].split("\n## ", 1)[0]
            self.assertIn("Console command", section)
            self.assertNotIn("**Valve registration:", section)

    def test_supplementary_sources_are_hash_checked(self):
        with tempfile.TemporaryDirectory() as directory:
            (Path(directory) / "extra.txt").write_bytes(b"replacement")
            manifest = {"files": {}, "supplementary_evidence": {"extra.txt": {"sha256": "mismatch"}}}
            with self.assertRaisesRegex(ValueError, "extra.txt"):
                reference.read_sources(manifest, directory)

    def test_refresh_rejects_changed_source_bytes(self):
        with tempfile.TemporaryDirectory() as directory:
            file = Path(directory) / "source.txt"
            file.write_bytes(b"expected")
            manifest = {"files": {"source.txt": {"sha256": hashlib.sha256(b"expected").hexdigest()}}}
            self.assertEqual(reference.read_sources(manifest, directory), {"source.txt": "expected"})
            file.write_bytes(b"different snapshot")
            with self.assertRaisesRegex(ValueError, "SHA-256 mismatch"):
                reference.read_sources(manifest, directory)


class DownloadTests(unittest.TestCase):
    """Every case uses a local stand-in for the network."""

    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.target = Path(directory.name) / "new" / "pins"
        self.remote = {"convars.txt": b"convars", "upstream-README.md": b"readme"}
        self.manifest = {"valve_commit": "a" * 40, "upstream_commit": "b" * 40, "files": {
            name: {"path": name.removeprefix("upstream-"), "sha256": hashlib.sha256(data).hexdigest()}
            for name, data in self.remote.items()}}
        self.requests = []

    def download(self):
        def urlopen(url, timeout):
            self.requests.append(url)
            data = self.remote["upstream-README.md" if url.endswith("README.md") else "convars.txt"]
            if data is None:
                raise OSError("offline")
            return io.BytesIO(data)

        with patch("urllib.request.urlopen", urlopen), contextlib.redirect_stdout(io.StringIO()) as out:
            reference.download(self.manifest, self.target)
        return out.getvalue()

    def test_fetches_declared_commits_once_and_refresh_accepts_the_result(self):
        self.assertIn("2 pinned files verified", self.download())
        self.assertEqual(sorted(self.requests), [
            f"https://raw.githubusercontent.com/Sqooky/OptimizationLock/{'b' * 40}/README.md",
            f"https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/{'a' * 40}/convars.txt"])
        self.assertEqual({path.name: path.read_bytes() for path in self.target.iterdir()}, self.remote)
        self.assertEqual(reference.read_sources(self.manifest, self.target),
                         {name: data.decode() for name, data in self.remote.items()})
        self.assertIn("0 downloaded", self.download())
        self.assertEqual(len(self.requests), 2)
        (self.target / "convars.txt").unlink()
        with self.assertRaisesRegex(ValueError, "lacks convars.txt.*--download"):
            reference.read_sources(self.manifest, self.target)
        self.assertIn("1 downloaded", self.download())

    def test_a_failed_or_altered_transfer_writes_nothing(self):
        for data, message in ((b"altered", "SHA-256 mismatch"), (b" ", "empty source"), (None, "could not fetch https")):
            self.remote["convars.txt"] = data
            with self.subTest(message=message), self.assertRaisesRegex((ValueError, OSError), message):
                self.download()
            self.assertFalse(self.target.exists())

    def test_a_different_local_file_is_kept_and_nothing_is_fetched(self):
        self.target.mkdir(parents=True)
        (self.target / "convars.txt").write_bytes(b"another pin")
        with self.assertRaisesRegex(ValueError, "different convars.txt"):
            self.download()
        self.assertEqual({path.name: path.read_bytes() for path in self.target.iterdir()}, {"convars.txt": b"another pin"})
        self.assertEqual(self.requests, [])


if __name__ == "__main__":
    unittest.main()
