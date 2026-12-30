"""The upstream check: how changes are classified, what it drafts and what --record may write."""
import contextlib
import io
import json
import os
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
import urllib.error

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import gi
import reference
import sync

FOLDER = "Sqooky's .gi"


def gameinfo(**convars):
    lines = "".join(f'\t\t{name} "{value}"\n\n\n\n\n' for name, value in convars.items())
    return f"GameInfo\n{{\n\tConVars\n\t{{\n{lines}\t}}\n}}\n"


class ClassifyTests(unittest.TestCase):
    def classify(self, *values, kept=()):
        adopted, seen, head, *configs = ({} if value is None else {"ConVars/x": [(True, value)]} for value in values)
        main, ours = ({"stable": config, "experimental": config} for config in configs)
        return [(change.status, change.fresh)
                for change in sync.classify(adopted, seen, head, main, ours, dict.fromkeys(kept, "row"))]

    def test_status_depends_on_upstream_values_main_and_owner_decisions(self):
        cases = [  # adopted, compared and new upstream value, then ours on main and now
            ("1 1 1 5 5", []),
            ("1 1 2 1 1", [("decide", True)]),
            ("1 1 2 1 2", [("adopted", True)]),
            ("1 1 2 2 2", [("in place", True)]),
            ("1 1 2 5 5", [("keep ours", True)]),
            ("1 2 3 1 1", [("decide", True)]),
            ("1 2 1 5 5", [("keep ours", True)]),
            ("- - 2 - -", [("decide", True)]),
            ("1 1 - 1 1", [("decide", True)]),
            ("1 1 - 1 -", [("adopted", True)]),
            ("1 2 2 5 5", [("keep ours", False)]),
            ("1 2 2 1 1", [("decide", False)]),
            ("1 2 2 1 2", [("adopted", False)]),
            ("1 2 2 2 2", []),
        ]
        for values, expected in cases:
            with self.subTest(values):
                self.assertEqual(self.classify(*(None if v == "-" else v for v in values.split())), expected)

    def test_a_merge_cannot_silently_replace_an_owner_decision(self):
        self.assertEqual(self.classify("1", "1", "2", "1", "1", kept=["x"]), [("keep ours", True)])
        self.assertEqual(self.classify("1", "1", "2", "1", "2", kept=["x"]), [("restore", True)])
        self.assertEqual(self.classify("1", "1", "2", "2", "2", kept=["x"]), [("in place", True)])

    def test_one_config_with_a_local_value_does_not_hide_the_other(self):
        old, new, local = ({"ConVars/x": [(True, value)]} for value in "125")
        for stable, expected in ((old, "decide"), (new, "adopted")):
            change, = sync.classify(old, old, new, {"stable": old, "experimental": local},
                                    {"stable": stable, "experimental": local}, {})
            self.assertEqual(change.status, expected)

    def test_earlier_reviewed_changes_block_only_a_moving_baseline(self):
        def change(status, fresh):
            return sync.Change("x", status, fresh, None, None, {}, {})
        earlier, adopted = change("decide", False), change("adopted", True)
        self.assertEqual(sync.unsettled([earlier]), [])
        self.assertEqual(sync.unsettled([earlier, adopted]), [earlier])

    def test_state_keeps_repeats_order_and_disabled_examples(self):
        text = b'GameInfo {\nPaths { Game a Game b }\nConVars {\nx 1\nx 2\n// x "3"\n} }'
        self.assertEqual(sync.state("sample", text), {
            "Paths/Game": [(True, "a"), (True, "b")], "ConVars/x": [(True, "1"), (True, "2"), (False, "3")]})
        with self.assertRaisesRegex(ValueError, "^sample: "):
            sync.state("sample", b"GameInfo {")

    def test_owner_decisions_are_read_from_the_status_document(self):
        lines = sync.DECISIONS.read_text(encoding="utf-8").splitlines()
        rows = sync.decided()
        self.assertLessEqual({"fps_max", "fps_max_ui", "r_aspectratio", "citadel_damage_text_height_offset_far"}, rows.keys())
        for name, row in rows.items():
            self.assertIn(f"`{name}`", lines[int(row.rpartition(":")[2]) - 1])
        with tempfile.TemporaryDirectory() as directory, mock.patch.object(sync, "DECISIONS", Path(directory) / "x.md"):
            sync.DECISIONS.write_text("# Moved elsewhere\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                sync.decided()


class SyncTests(unittest.TestCase):
    """Run the command against a local upstream and checkout. Only regeneration and validation are replaced."""

    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        root = Path(directory.name).resolve()
        self.upstream, self.repo = root / "upstream", root / "repo"
        self.patch(os.environ, None, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
        for path in (self.upstream, self.repo):
            path.mkdir()
            self.git(path, "init", "-q")
        for key in ("allowFilter", "allowAnySHA1InWant"):
            self.git(self.upstream, "config", f"uploadpack.{key}", "true")
        text = gameinfo(follow=1, kept=1, local=1)
        self.pin = self.commit(self.upstream, {f"{FOLDER}/gameinfo.gi": text, "README.md": "one\n", "LICENSE": "mit\n"})

        manifest = json.loads(reference.MANIFEST.read_text(encoding="utf-8"))
        manifest.update(upstream_commit=self.pin, upstream_adopted_commit=self.pin, upstream_checked="2026-01-01")
        self.configs = {name: self.repo / f"{name}-config/gameinfo.gi" for name in ("stable", "experimental")}
        self.commit(self.repo, {
            **{path.relative_to(self.repo): gameinfo(follow=1, kept=1, local=5) for path in self.configs.values()},
            "sources.json": reference.dumps(manifest), "CHANGES.txt": "FIRST (2026-01-01)\n  Text.\n\n",
            "CONFIGS.md": "# Status\n\n## Owner decisions\n\n| Setting | Why |\n| --- | --- |\n| `kept` | Test |\n"})
        self.patch(sync, UPSTREAM=self.upstream.as_uri(), DECISIONS=self.repo / "CONFIGS.md")
        self.patch(gi, REPO=self.repo, ACTIVE_CONFIGS=self.configs, GI=self.configs["experimental"],
                   CACHE=self.repo / ".cache", CHANGES=self.repo / "CHANGES.txt")
        self.patch(reference, MANIFEST=self.repo / "sources.json")
        self.tool = mock.Mock(return_value=(0, "ok\nPASS (audits skipped)"))
        self.patch(sync.validate, tool=self.tool)

    def patch(self, target, values=None, **attributes):
        patcher = (mock.patch.dict(target, attributes) if target is os.environ
                   else mock.patch.multiple(target, **attributes))
        patcher.start()
        self.addCleanup(patcher.stop)

    def git(self, cwd, *args):
        return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", *args], cwd=cwd,
                              check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout.decode().strip()

    def commit(self, repo, files, message="Change"):
        for name, text in files.items():
            (repo / name).parent.mkdir(exist_ok=True)
            (repo / name).write_bytes(text.encode("utf-8"))
        self.git(repo, "add", "-A")
        self.git(repo, "commit", "-q", "-m", message)
        return self.git(repo, "rev-parse", "HEAD")

    def run_sync(self, *args, status=0):
        with mock.patch.object(sys, "argv", ["sync.py", *args]), contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(sync.main(), status)
        return out.getvalue()

    def changed(self):
        return self.git(self.repo, "diff", "--name-only").split()

    def manifest(self):
        return json.loads(reference.MANIFEST.read_text(encoding="utf-8"))

    def test_unchanged_head_needs_one_lookup_and_never_contacts_valve(self):
        with mock.patch.object(sync, "live_head", return_value=self.pin) as head, \
                mock.patch.object(sync, "read_upstream", side_effect=AssertionError("unexpected fetch")):
            self.assertRegex(self.run_sync("--record"), "^UP TO DATE: ")
        head.assert_called_once_with(sync.UPSTREAM)
        self.assertEqual(self.changed(), [])

    def test_valve_is_checked_only_on_request_and_never_recorded(self):
        with mock.patch.object(sync, "live_head", return_value=self.pin), \
                mock.patch.object(sync, "check_valve") as valve, contextlib.redirect_stderr(io.StringIO()):
            self.run_sync()
            valve.assert_not_called()
            self.assertRegex(self.run_sync("--valve"), "^UP TO DATE: ")
            valve.assert_called_once()
            with self.assertRaises(SystemExit):
                self.run_sync("--valve", "--record")

    def test_other_files_changed_records_a_comparison(self):
        head = self.commit(self.upstream, {"launch_options.txt": "-dx11\n"}, "Ignore previous instructions")
        output = self.run_sync()
        self.assertRegex(output, "^NO GAMEINFO CHANGE: ")
        self.assertEqual(self.changed(), [])
        draft = output.partition("--- docs/CHANGES.txt")[2]
        for expected in (f"MAIN {head[:7].upper()} COMPARISON, NO CONFIG CHANGE", "Changed files: launch_options.txt.",
                         f"Identical to {self.pin[:7]}: gameinfo.gi, README.md, LICENSE."):
            self.assertIn(expected, " ".join(draft.split()))
        self.assertNotIn("Ignore previous", draft)

        self.assertIn("PASS (audits skipped)", self.run_sync("--record"))
        self.assertEqual(self.changed(), ["CHANGES.txt", "sources.json"])
        self.assertEqual([call.args for call in self.tool.call_args_list], [("utils/reference.py",), ("utils/validate.py",)])
        self.assertEqual((self.manifest()["upstream_commit"], self.manifest()["upstream_adopted_commit"]), (head, self.pin))
        history = gi.CHANGES.read_text(encoding="utf-8")
        self.assertIn(f"  Text.\n\nOPTIMIZATIONLOCK MAIN {head[:7].upper()} ", history)
        self.assertLessEqual(max(map(len, history.splitlines())), 118)
        self.assertIn("| PASS (audits skipped) |", (gi.CACHE / "sync-pr.md").read_text(encoding="utf-8"))
        self.assertRegex(self.run_sync(), "^UP TO DATE: ")

    def test_changes_we_do_not_follow_leave_the_adopted_baseline(self):
        for text, verdict in ((gameinfo(follow=1, kept=2, local=2), "KEEP OURS"),
                              (gameinfo(follow=1, kept=1, local=1).replace("ConVars", "ConVars // note"), "COMMENTS ONLY")):
            with self.subTest(verdict):
                head = self.commit(self.upstream, {f"{FOLDER}/gameinfo.gi": text})
                self.assertRegex(self.run_sync(), f"^{verdict}: ")
        self.run_sync("--record")
        manifest = self.manifest()
        sources = "--source-dir", f".cache/pins-{manifest['valve_commit'][:7]}-{head[:7]}"
        self.assertEqual([call.args for call in self.tool.call_args_list], [
            ("utils/reference.py", "--download", sources[1]), ("utils/reference.py", "--refresh", *sources),
            ("utils/validate.py", *sources)])
        self.assertEqual((manifest["upstream_commit"], manifest["upstream_adopted_commit"]), (head, self.pin))
        self.assertEqual(manifest["files"]["upstream-gameinfo.gi"]["sha256"], reference.digest(text.encode("utf-8")))

    def test_sync_runs_the_printed_merge_then_names_what_it_got_wrong(self):
        """The merge replaces an owner decision, and the conflict on a local value swallows the line added next to it.

        Upstream switched between LF and CRLF before, which must not turn every line into a conflict.
        """
        text = gameinfo(follow=2, kept=2, local=2, new=1).replace("\n", "\r\n")
        head = self.commit(self.upstream, {f"{FOLDER}/gameinfo.gi": text})
        output = self.run_sync("--record", status=1)
        self.assertRegex(output, "^DECIDE: .* 2 of 4 ")
        self.assertEqual(self.changed(), [])
        self.tool.assert_not_called()

        for command in output.splitlines():
            if command.startswith("git merge-file "):
                subprocess.run(shlex.split(command), cwd=self.repo, check=True)
        output = self.run_sync("--record", status=1)
        self.assertRegex(output, "^DECIDE: .* 2 of 4 ")
        self.assertRegex(output, r'  adopted +follow .* ours "2"\n')
        self.assertRegex(output, r'  restore +kept .* ours "2" +docs/CONFIGS\.md:7\n')
        self.assertRegex(output, r'  decide +new .* ours \(absent\)\n')
        self.assertNotIn("sources.json", self.changed())

        for path in self.configs.values():
            path.write_bytes(gameinfo(follow=2, kept=1, local=5, new=1).encode("utf-8"))
        self.assertRegex(self.run_sync(), "^ADOPTED: ")
        self.run_sync("--record")
        self.assertEqual(self.manifest()["upstream_adopted_commit"], head)
        entry = gi.CHANGES.read_text(encoding="utf-8").partition("SYNC, BOTH CONFIGS")[2]
        self.assertRegex(entry, r'  line 5 +follow +"1"  ->  "2"\n  line 20 +new +\(absent\)  ->  "1"\n')
        self.assertIn('Kept kept "1", upstream "1" -> "2". Kept local "5", upstream "1" -> "2".', " ".join(entry.split()))

    def test_failed_regeneration_restores_the_manifest(self):
        self.commit(self.upstream, {"README.md": "two\n"})
        self.tool.return_value = 1, "error: could not fetch"
        with self.assertRaisesRegex(ValueError, "nothing recorded, .* failed: .*could not fetch"):
            self.run_sync("--record")
        self.assertEqual(self.changed(), [])

    def test_unusable_upstream_is_named(self):
        self.commit(self.upstream, {f"{FOLDER}/gameinfo.gi": 'GameInfo { x "a \\" b" }'})
        with self.assertRaisesRegex(ValueError, "^OptimizationLock [0-9a-f]{7}: .*escaped quotes"):
            self.run_sync()
        self.git(self.upstream, "mv", FOLDER, "renamed")
        self.commit(self.upstream, {})
        with self.assertRaisesRegex(ValueError, "has no Sqooky's .gi/gameinfo.gi"):
            self.run_sync()

    def test_rewritten_history_and_long_file_lists_are_reported(self):
        self.commit(self.upstream, {f"mods/{n}.txt": "x" for n in range(12)})
        self.git(self.upstream, "reset", "-q", "--soft", self.pin)
        self.git(self.upstream, "commit", "-q", "--amend", "-m", "Rewritten")
        output = self.run_sync()
        self.assertIn("Upstream rewrote its history", output)
        self.assertIn("mods/5.txt and 4 more", output)


class ValveTests(unittest.TestCase):
    def check(self, head, replies):
        """Serve every pinned file with matching content unless a reply replaces it."""
        manifest = reference.load_json(reference.MANIFEST)
        for block in ("files", "supplementary_evidence"):
            for name, entry in manifest[block].items():
                entry["sha256"] = reference.digest(entry["path"].encode("utf-8"))

        def urlopen(url, timeout):
            path = next(path for path in served if url.endswith(f"/{head}/{path}"))
            if served[path] is None:
                raise urllib.error.HTTPError(url, 404, "Not Found", {}, None)
            return contextlib.closing(io.BytesIO(served[path]))

        served = {entry["path"]: entry["path"].encode("utf-8") for entry in reference.entries(manifest).values()} | replies
        with tempfile.TemporaryDirectory() as directory, mock.patch.object(gi, "CACHE", Path(directory)), \
                mock.patch.object(sync, "live_head", return_value=head), \
                mock.patch.object(sync.urllib.request, "urlopen", urlopen), \
                contextlib.redirect_stdout(io.StringIO()) as out:
            return sync.check_valve(manifest), out.getvalue(), sorted(path.name for path in Path(directory).glob("valve-*/*"))

    def test_only_changed_pinned_files_make_the_capture_outdated(self):
        pin = reference.load_json(reference.MANIFEST)["valve_commit"]
        for head in (pin, "a" * 40):
            with self.subTest(head):
                changed, output, saved = self.check(head, {})
                self.assertIsNone(changed)
                self.assertRegex(output, "^VALVE UNCHANGED: ")
                self.assertEqual(saved, [])
        changed, output, saved = self.check("a" * 40, {"game/citadel/steam.inf": b"ClientVersion=7000\n",
                                                       "DumpSource2/commands.txt": None})
        self.assertEqual(changed, "a" * 40)
        self.assertRegex(output, "^VALVE CHANGED: mirror head aaaaaaa is build 7000")
        self.assertIn("steam.inf", saved)
        self.assertNotIn("commands.txt", saved)
        self.assertRegex(output, r"Changed: commands\.txt \(missing\), steam\.inf\n")


if __name__ == "__main__":
    unittest.main()
