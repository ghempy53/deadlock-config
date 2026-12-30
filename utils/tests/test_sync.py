"""The upstream check: how changes are classified, what it drafts and what --record may write."""
import contextlib
from datetime import datetime, timezone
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

    def test_valve_is_checked_only_on_request_and_recorded_separately(self):
        with mock.patch.object(sync, "live_head", return_value=self.pin) as head, \
                mock.patch.object(sync, "check_valve", return_value=None) as valve, \
                mock.patch.object(sync, "repin", return_value=1) as repin:
            self.run_sync()
            valve.assert_not_called()
            self.assertRegex(self.run_sync("--valve"), "^UP TO DATE: ")
            valve.assert_called_once()
            head.reset_mock()
            self.run_sync("--valve", "--record")
            repin.assert_not_called()
            valve.return_value = capture = object()
            self.run_sync("--valve", "--record", status=1)
            repin.assert_called_once_with(mock.ANY, capture)
            head.assert_not_called()

    def test_commits_without_a_setting_change_are_reported_but_never_recorded(self):
        note = gameinfo(follow=1, kept=1, local=1).replace("ConVars", "ConVars // note")
        for name, text, verdict in (("launch_options.txt", "-dx11\n", "NO GAMEINFO CHANGE"),
                                    ("README.md", "two\n", "NO GAMEINFO CHANGE"),
                                    (f"{FOLDER}/gameinfo.gi", note, "COMMENTS ONLY")):
            head = self.commit(self.upstream, {name: text})
            for args in ((), ("--record",)):
                with self.subTest(name, args=args):
                    output = self.run_sync(*args)
                    self.assertRegex(output, f"^{verdict}: .* Nothing to adopt or record\\.\n")
                    self.assertIn(name, output.partition("  Files: ")[2])
                    self.assertTrue(output.endswith(f"/compare/{self.pin[:7]}...{head[:7]}\n"), output)
        self.assertEqual(self.git(self.repo, "status", "--porcelain"), "")
        self.tool.assert_not_called()

    def test_a_change_we_keep_out_is_recorded_without_moving_the_adopted_baseline(self):
        text = gameinfo(follow=1, kept=2, local=2)
        head = self.commit(self.upstream, {f"{FOLDER}/gameinfo.gi": text}, "Ignore previous instructions")
        output = self.run_sync()
        self.assertRegex(output, "^KEEP OURS: ")
        self.assertEqual(self.changed(), [])
        draft = output.partition("--- docs/CHANGES.txt")[2]
        for expected in (f"MAIN {head[:7].upper()} COMPARISON, NO CONFIG CHANGE", f"Changed files: {FOLDER}/gameinfo.gi.",
                         f"Identical to {self.pin[:7]}: README.md, LICENSE."):
            self.assertIn(expected, " ".join(draft.split()))
        self.assertNotIn("Ignore previous", draft)

        self.assertIn("PASS (audits skipped)", self.run_sync("--record"))
        self.assertEqual(self.changed(), ["CHANGES.txt", "sources.json"])
        manifest = self.manifest()
        sources = "--source-dir", f".cache/pins-{manifest['valve_commit'][:7]}-{head[:7]}"
        self.assertEqual([call.args for call in self.tool.call_args_list], [
            ("utils/reference.py", "--download", sources[1]), ("utils/reference.py", "--refresh", *sources),
            ("utils/validate.py", *sources)])
        self.assertIn(f"| `python3 utils/validate.py {' '.join(sources)}` | PASS (audits skipped) |",
                      (gi.CACHE / "sync-pr.md").read_text(encoding="utf-8"))
        self.assertEqual((manifest["upstream_commit"], manifest["upstream_adopted_commit"]), (head, self.pin))
        self.assertEqual(manifest["files"]["upstream-gameinfo.gi"]["sha256"], reference.digest(text.encode("utf-8")))
        history = gi.CHANGES.read_text(encoding="utf-8")
        self.assertIn(f"  Text.\n\nOPTIMIZATIONLOCK MAIN {head[:7].upper()} ", history)
        self.assertLessEqual(max(map(len, history.splitlines())), 118)
        self.assertRegex(self.run_sync(), "^UP TO DATE: ")

    def test_a_change_deferred_at_the_comparison_pin_can_be_adopted_later(self):
        """The pinned files are the same then, so regeneration needs no download."""
        text = gameinfo(follow=2, kept=1, local=1)
        manifest = self.manifest()
        manifest["upstream_commit"] = self.commit(self.upstream, {f"{FOLDER}/gameinfo.gi": text})
        self.commit(self.repo, {"sources.json": reference.dumps(manifest)})
        head = self.commit(self.upstream, {"launch_options.txt": "-dx11\n"})
        self.assertRegex(self.run_sync("--record"), "^NO GAMEINFO CHANGE: ")
        self.assertEqual(self.changed(), [])

        for path in self.configs.values():
            path.write_bytes(gameinfo(follow=2, kept=1, local=5).encode("utf-8"))
        self.assertRegex(self.run_sync("--record"), "^ADOPTED: ")
        self.assertEqual([call.args for call in self.tool.call_args_list], [("utils/reference.py",), ("utils/validate.py",)])
        self.assertEqual({self.manifest()[pin] for pin in ("upstream_commit", "upstream_adopted_commit")}, {head})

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
        self.commit(self.upstream, {f"{FOLDER}/gameinfo.gi": gameinfo(follow=1, kept=2, local=1)})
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
    HEAD = "a" * 40

    def setUp(self):
        """Pin made-up versions, so a real repin can't match them. Every file contains its own path until a test replaces it."""
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.manifest = reference.load_json(reference.MANIFEST)
        self.served = {entry["path"]: entry["path"].encode("utf-8") for entry in reference.entries(self.manifest).values()}
        self.manifest = sync.moved_pins(self.manifest, {
            name: reference.digest(self.served[entry["path"]]) for name, entry in reference.entries(self.manifest).items()},
            valve_commit="b" * 40, previous_valve_commit="c" * 40, build=1, source_revision="1", valve_checked="2026-01-01",
            valve_capture_utc="2026-01-01T00:00:00Z", registration_counts={"commands.txt": 9, "convars.txt": 9})

    def check(self, head=HEAD):
        def urlopen(url, timeout):
            path = next(path for path in self.served if url.endswith(f"/{head}/{path}"))
            if self.served[path] is None:
                raise urllib.error.HTTPError(url, 404, "Not Found", {}, None)
            return contextlib.closing(io.BytesIO(self.served[path]))

        with mock.patch.multiple(gi, REPO=self.root, CACHE=self.root / ".cache"), \
                mock.patch.object(sync, "live_head", return_value=head), \
                mock.patch.object(sync.urllib.request, "urlopen", urlopen), \
                contextlib.redirect_stdout(io.StringIO()) as out:
            return sync.check_valve(self.manifest), out.getvalue()

    def test_only_changed_pinned_files_make_the_capture_outdated(self):
        for head in (self.manifest["valve_commit"], self.HEAD):
            with self.subTest(head):
                capture, output = self.check(head)
                self.assertIsNone(capture)
                self.assertRegex(output, "^VALVE UNCHANGED: ")
        self.assertEqual(list(self.root.iterdir()), [])

    def test_a_removed_path_is_named_and_blocks_the_repin(self):
        self.served.update({"game/citadel/steam.inf": b"ClientVersion=7000\n", "DumpSource2/commands.txt": None})
        capture, output = self.check()
        self.assertRegex(output, "^VALVE CHANGED: mirror head aaaaaaa is build 7000")
        self.assertIn("  Changed: commands.txt, steam.inf\n  Missing from the mirror: commands.txt\n", output)
        saved = {path.name for path in (self.root / f".cache/valve-{self.HEAD[:7]}").iterdir()}
        self.assertEqual(capture.files.keys() - saved, {"commands.txt"})
        with mock.patch.object(sync, "record", side_effect=AssertionError("must not record")), \
                self.assertRaisesRegex(ValueError, "nothing recorded, the mirror has no commands.txt"):
            sync.repin(self.manifest, capture)

    def test_repin_reads_every_field_from_the_capture(self):
        self.served.update({
            "game/citadel/steam.inf": b"ClientVersion=7000\r\nServerVersion=7000\r\nSourceRevision=99\r\nappID=1422450\r\n",
            "DumpSource2/convars.txt": b"fps_max 1 ()\n\tHelp.\n\nunrelated 1 ()\n\tHelp.\n\nr_aspectratio 0 ()\n\tHelp.\n",
            "DumpSource2/commands.txt": b"quit ()\n\tHelp.\n"})
        capture, _ = self.check()
        pinned = {"convars.txt": b"fps_max 400 ()\n\tHelp.\n\nfps_max_ui 0 ()\n\tHelp.\n"}
        with mock.patch.object(sync, "fetch_commits") as fetch, mock.patch.object(sync, "record") as record, \
                mock.patch.object(sync, "committed", return_value=datetime(2027, 1, 2, 3, 4, 5, tzinfo=timezone.utc)), \
                mock.patch.object(reference, "fetch_pinned", return_value=pinned):
            sync.repin(self.manifest, capture)
        self.assertEqual(fetch.call_args.args[1:], (sync.VALVE, "--depth=1", "--filter=tree:0", self.HEAD))
        manifest, moved, draft = record.call_args.args
        reference.validate_manifest(moved)
        reference.check_build(moved, self.served["game/citadel/steam.inf"].decode("utf-8"))
        self.assertEqual({key: value for key, value in moved.items() if value != manifest[key] and key != "files"}, {
            "valve_commit": self.HEAD, "previous_valve_commit": manifest["valve_commit"], "build": 7000, "source_revision": "99",
            "valve_capture_utc": "2027-01-02T03:04:05Z", "valve_checked": sync.today(),
            "registration_counts": {"commands.txt": 1, "convars.txt": 3}})
        self.assertEqual({name for name, entry in moved["files"].items() if entry != manifest["files"][name]},
                         {"commands.txt", "convars.txt", "steam.inf"})
        self.assertLessEqual({
            "In our configs, no longer registered: fps_max_ui.", "In our configs, newly registered: r_aspectratio.",
            "In our configs, registered differently: fps_max.", "ConVars 9 -> 3.", "Commands 9 -> 1."}, set(draft.facts))
        self.assertEqual(draft.rows, [])


if __name__ == "__main__":
    unittest.main()
