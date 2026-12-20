#!/usr/bin/env python3
"""Regression checks for inventory/validation semantics; no game or network access."""
from pathlib import Path
import tempfile
import unittest
import sys
import contextlib
import io
import json
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import check
import compare
import convars
import gi
import nondefaults
import reference
import stock_diff
import upstream_diff


FIXTURE = '''"GameInfo" {
    "ConVars" {
        example "1"
        // disabled "2" // retained candidate
        // END OF CONFIG
        // server_note "3"
        custom_after_marker "4"
        rate {
            min "98304"
            default "786432"
            max "1000000"
            // nested_disabled "5"
        }
        versioned { version "2" default "3" }
        example "6"
    }
}
'''


class InventoryTests(unittest.TestCase):
    def test_direct_inventory_and_real_tail(self):
        settings = gi.settings(FIXTURE.splitlines())
        self.assertEqual([(s.name, s.value, s.active, s.region) for s in settings], [
            ('example', '1', True, 'tweak'), ('disabled', '2', False, 'tweak'),
            ('server_note', '3', False, 'svdoc'), ('custom_after_marker', '4', True, 'tweak'),
            ('example', '6', True, 'tail'),
        ])

    def test_inline_blocks_and_multiple_assignments(self):
        text = 'GameInfo { ConVars { a "1" a "2" nested { min "3" } } }'
        self.assertEqual([(s.name, s.value) for s in gi.settings(text.splitlines())], [('a', '1'), ('a', '2')])
        text = 'GameInfo { ConVars { a 1 rate { min 1 default 2 max 3 } b 2 } }'
        self.assertEqual([s.region for s in gi.settings(text.splitlines())], ['tweak', 'tail'])

    def test_quoted_braces_do_not_change_depth(self):
        text = FIXTURE.replace('example "1"', 'example "{ // }"')
        self.assertEqual(len(gi.settings(text.splitlines())), 5)
        self.assertEqual(gi.convars_bounds(text.splitlines()), (1, 15))

    def test_missing_or_malformed_convars(self):
        for text in ('GameInfo { x "1" }', 'GameInfo { ConVars { x "1" }', 'GameInfo { ConVars { x } }'):
            with self.assertRaises(ValueError):
                gi.settings(text.splitlines())

    def test_unconsumed_or_ambiguous_roots_and_unsupported_syntax(self):
        for text in (FIXTURE + FIXTURE, FIXTURE + ' orphan "1"', 'GameInfo { ConVars {} ConVars {} }',
                     'GameInfo { ConVars {} convars {} }', 'GameInfo { ConVars {} ConVars 1 }',
                     'GameInfo { ConVars { x "open\nclose" } }', 'GameInfo { ConVars { "" 1 } }',
                     'GameInfo { ConVars { #base "another" } }', 'GameInfo { ConVars { x 1 [$WIN32] 2 } }'):
            with self.subTest(text=text), self.assertRaises(ValueError):
                gi.gameinfo_root(text)

    def test_direct_candidates_and_notes_use_actual_section_bounds(self):
        text = ('GameInfo { same "ConVars" Other {} ConVars {\n'
                '  // "quoted.name" -.5e+1 // saved example\n'
                '  nested {\n  // inner 2\n  }\n'
                '  "enabled" true // default: true | note\n'
                '} Other {\n // elsewhere "0"\n} }')
        self.assertEqual([(s.name, s.value, s.def_tag) for s in gi.settings(text.splitlines())],
                         [('quoted.name', '-.5e+1', None), ('enabled', 'true', 'true')])
        self.assertIn("// ConVars/nested/inner = '2'", gi.declarations(text))
        self.assertIn("// Other/elsewhere = '0'", gi.declarations(text))

    def test_structure_flags_engine_names_mixed_metadata_and_empty_assignment_block(self):
        for body in ('a 1 Engine2 {}', 'a 1 a { min 0 }', 'Empty {}'):
            errors = []
            check.check_settings(['GameInfo { ConVars { ' + body + ' } }'], errors, [])
            self.assertTrue(errors, body)

    def test_duplicate_exemption_restricted_to_stock_pair_in_tail(self):
        base = 'GameInfo { ConVars {\nrate { min 1 default 2 max 3 }\n'
        for values, expected in ((['0', '0'], 0), (['0', '0', '0'], 1), (['1', '0'], 1)):
            text = base + ''.join(f'snd_steamaudio_enable_pathing {v}\n' for v in values) + '} }'
            errors = []
            check.check_settings(text.splitlines(), errors, [], strict_duplicates=True)
            self.assertEqual(len(errors), expected)

    def test_bare_disabled_values_are_retained_without_treating_prose_as_settings(self):
        text = 'GameInfo {\nConVars {\n// boolean true\n// numeric 0.05\n// prose is not a setting\n}\n}'
        self.assertEqual([(s.name, s.value, s.active) for s in gi.settings(text.splitlines())],
                         [('boolean', 'true', False), ('numeric', '0.05', False)])

    def test_compare_preserves_direct_duplicates_and_separates_metadata(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'sample.gi'
            path.write_text(FIXTURE)
            variables, metadata, duplicates = compare.load(path)
        self.assertEqual(variables['example'], ['1', '6'])
        self.assertNotIn('rate/min', variables)
        self.assertIn("ConVars/rate/min = '98304'", metadata)
        self.assertEqual(duplicates, ['example'])

    def test_upstream_preserves_disabled_and_duplicate_assignments(self):
        state = upstream_diff.convar_state(FIXTURE)
        self.assertEqual(state['example'], [(True, '1'), (True, '6')])
        self.assertEqual(state['disabled'], [(False, '2')])
        self.assertNotIn('min', state)

    def test_duplicates_are_diagnostic_by_default_strict_when_requested(self):
        errors, warnings = [], []
        check.check_settings(FIXTURE.splitlines(), errors, warnings)
        self.assertFalse(errors)
        self.assertTrue(any('set 2 times' in warning for warning in warnings))
        check.check_settings(FIXTURE.splitlines(), errors, [], strict_duplicates=True)
        self.assertEqual(len(errors), 1)

    def test_dump_flags_ranges_and_unknown_scope(self):
        dump = gi.parse_dump('example 1 (archive, min: 0, max: 4)\n\tDescription.\n\nmissingflag 2 ()\n')
        self.assertEqual(dump['example'].flags, {'archive'})
        self.assertEqual(dump['example'].description, 'Description.')
        self.assertFalse(convars.in_range('5', dump['example']))
        self.assertEqual(convars.scope(dump['missingflag']), 'engine/unspecified')
        for value in ('nan', 'inf', 'unparseable', '1 2', '[2]', '1,', '0_1', '4.0000000000000001'):
            self.assertFalse(convars.in_range(value, dump['example']))

    def test_invalid_incomplete_and_wrong_registration_inputs(self):
        for text in ('x 3 (archive min: 2, max: 4)', 'x 3 (min: 1.0000000000000001, max: 1)',
                     'x 1 (enum: Bad Name)', 'x 1 (enum: A, enum: B)', '', '\torphan', 'valid 1 ()\n\tHelp.\ntruncated', 'valid 1 ()\nvalid 2 ()',
                     'x 1 (min: 4, max: 1)', 'x 1 (min: nan)', 'x 1 (min: 1, min: 2)', 'cmd (cheat)'):
            with self.subTest(text=text), self.assertRaises(ValueError):
                gi.parse_dump(text)
        with self.assertRaisesRegex(ValueError, 'missing help'):
            gi.parse_dump('valid 1 ()\n\tHelp.\ncut 2 ()', require_help=True)
        with self.assertRaises(ValueError):
            gi.parse_dump('valid 1 ()', commands=True)
        self.assertIn('+use', gi.parse_dump('+use (cheat)\n\tHelp.', commands=True, require_help=True))
        self.assertEqual(gi.parse_dump('empty "" ()')['empty'].default, '""')

    def test_audit_warns_on_archived_nondefault_requests_only(self):
        dump = gi.parse_dump('capped 120 (archive)\n\npinned 4 (archive)\n\nplain 1 ()\n\nblocked 1 (archive, gameinfo_cannot_override)\n')
        text = '"GameInfo" {\n    "ConVars" {\n        capped "0"\n        pinned "4"\n        plain "2"\n        // capped "5"\n    }\n}\n'
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'gameinfo.gi'
            path.write_text(text, encoding='utf-8')
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                status = convars.cmd_audit(dump, False, path)
        archived = [line for line in out.getvalue().splitlines() if ': archive:' in line]
        self.assertEqual(status, 0)
        self.assertEqual(len(archived), 1, out.getvalue())
        self.assertIn('capped', archived[0])
        self.assertTrue(archived[0].startswith('warn'))

    def test_stock_report_excludes_range_metadata_and_preserves_duplicates(self):
        self.assertEqual(nondefaults.stock_values(reference.inventory(FIXTURE)[0]), {'example': ['1', '6'], 'custom_after_marker': ['4']})

    def test_active_files_coverage_matches_keyvalues(self):
        for path in gi.config_paths('both'):
            lines = gi.read_lines(path)
            section = gi.gameinfo_root('\n'.join(lines)).section('ConVars')
            parsed = [(c.key, c.value, c.line) for c in section.children if c.value is not None]
            actual = [(s.name, s.value, s.line) for s in gi.settings(lines) if s.active]
            self.assertEqual(actual, parsed, str(path))

    def test_stock_compare_detects_conflict_even_when_duplicate_matches(self):
        stock = 'GameInfo { ConVars { example "1" } }'
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'sample.gi'
            path.write_text('GameInfo { ConVars { example "2" example "1" } }')
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                code = stock_diff.compare(path, stock)
        self.assertEqual(code, 0)  # Differences in ConVars are warnings, not structural errors.
        self.assertIn("ours '2'", output.getvalue())
        self.assertIn("stock declarations differ in structure, order or multiplicity", output.getvalue())
        self.assertIn("2 warning(s)", output.getvalue())  # Both the conflict and the extra occurrence.

    def test_stock_compare_includes_extra_nested_tail_metadata(self):
        ours = FIXTURE.replace('max "1000000"', 'max "1000000"\n            extra "7"')
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'sample.gi'
            path.write_text(ours)
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                stock_diff.compare(path, FIXTURE)
        self.assertIn('rate/extra', output.getvalue())

    def test_default_tags_in_bracket_and_column_forms(self):
        text = ('GameInfo {\nConVars {\n'
                'a "1" // text [def: "2"]\n'
                'b "1" // default: "3"   | text\n'
                'c "1" // default: 0.55 | text\n'
                'd "1" //                | text [default: "4"]\n'
                'e "1" //                | no tag; the default: "5" is prose\n'
                'f "1" // default: ""\n'
                '}\n}')
        self.assertEqual({s.name: s.def_tag for s in gi.settings(text.splitlines())},
                         {'a': '"2"', 'b': '"3"', 'c': '0.55', 'd': '"4"', 'e': None, 'f': '""'})

    def test_normalization_preserves_unknown_string_case(self):
        self.assertEqual(gi.normalize('TRUE'), '1')
        self.assertEqual(gi.normalize('1.0'), '1')
        self.assertNotEqual(gi.normalize('TextureName'), gi.normalize('texturename'))
        self.assertNotEqual(gi.normalize('one,two'), gi.normalize('one two'))
        self.assertNotEqual(gi.normalize('[1]2'), gi.normalize('12'))
        self.assertNotEqual(gi.normalize('1,,2'), gi.normalize('1 2'))
        self.assertNotEqual(gi.normalize('10000000000000000001'), gi.normalize('10000000000000000000'))
        self.assertEqual(gi.normalize('[1, 2.0, .5]'), gi.normalize('1 2 0.5'))

    def test_cache_refs_cannot_escape_cache_directory(self):
        self.assertEqual(gi.cache_ref('feature/test'), 'feature%2Ftest')
        self.assertNotIn('/', gi.cache_ref('../../other'))


class ComparisonTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.a = Path(directory.name) / "before"
        self.b = Path(directory.name) / "after"

    def invoke(self, module, *args):
        with mock.patch.object(sys, "argv", [module.__name__, *map(str, args)]), \
                mock.patch.object(gi, "fetch", side_effect=AssertionError("unexpected network")), \
                contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(module.main(), 0)
        return out.getvalue()

    def test_adoption_is_independent_of_latest_check(self):
        with mock.patch.object(upstream_diff, "MANIFEST", self.a):
            for adopted in ("a" * 40, "b" * 7, None):
                self.a.write_text(json.dumps({"upstream_commit": "c" * 40, "upstream_adopted_commit": adopted}))
                if adopted == "a" * 40:
                    self.assertEqual(upstream_diff.last_synced(), adopted)
                else:
                    with self.assertRaises(ValueError):
                        upstream_diff.last_synced()

    def test_comparators_preserve_key_interleaving_boundaries_and_disabled_entries(self):
        text = ('GameInfo { Paths { Game a Mod b Game c } Paths {} ConVars { x 1 y 2\n'
                '// candidate 1\n nested {} } }')
        self.a.write_text(text)
        for old, new in (("Game a Mod b", "Mod b Game a"), ("Paths {}", ""), ("x 1 y 2", "y 2 x 1"),
                         ("// candidate 1", "// candidate 2"), ("nested {}", ""), ("x 1", "x true")):
            with self.subTest(old=old):
                self.b.write_text(text.replace(old, new))
                self.assertIn("@@", self.invoke(compare, self.a, self.b))
                upstream = self.invoke(upstream_diff, "--old-file", self.a, "--new-file", self.b)
                self.assertIn("@@", upstream)
                self.assertNotIn("Only comments", upstream)

    def test_identical_malformed_upstream_files_still_fail(self):
        for path in (self.a, self.b):
            path.write_text("GameInfo { ConVars {")
        with self.assertRaises(ValueError):
            self.invoke(upstream_diff, "--old-file", self.a, "--new-file", self.b)

    def test_enum_metadata_is_not_a_flag(self):
        sample = 'lb_debug_silhouette "" (enum: ESilhouetteType_t, cheat enum_value)\n\tHelp.'
        record = gi.parse_dump(sample)['lb_debug_silhouette']
        self.assertEqual(record.flags, {'cheat', 'enum_value'})
        self.assertIn('enum ESilhouetteType_t', convars.describe(record))
        self.a.write_text(sample)
        self.b.write_text(sample.replace('ESilhouetteType_t', 'OtherType'))
        result = self.invoke(convars, "diff", "--old-file", self.a, "--new-file", self.b)
        self.assertIn("enum 'ESilhouetteType_t' -> 'OtherType'", result)

    def test_offline_dump_diff_marks_newly_registered_local_names(self):
        self.a.write_text('x 0 (cheat)\n\tHelp.\n')
        self.b.write_text('x 1 (archive)\n\tNew help.\n\nfps_max 1 ()\n\tHelp.\n')
        result = self.invoke(convars, "diff", "--old-file", self.a, "--new-file", self.b)
        self.assertIn("fps_max = '1'  []   <- gameinfo.gi:", result)
        self.assertIn("default '0' -> '1'", result)
        self.assertIn("flags +archive -cheat", result)
        self.assertIn("help 'Help.' -> 'New help.'", result)

    def test_stock_tracks_duplicate_order_and_nested_empty_sections(self):
        stock = 'GameInfo { a 1 a 2 Engine2 { Nested {} } ConVars { x 1 y 2 x 3 } }'
        for before, after, signal in (('a 1', 'a 0', 'error  top-level'), ('Nested {}', '', 'error  section Engine2'),
                                      ('x 1 y 2', 'y 2 x 1', 'order or multiplicity'),
                                      ('x 1 y 2 x 3', 'x 3 y 2 x 1', 'expected')):
            self.a.write_text(stock.replace(before, after))
            with contextlib.redirect_stdout(io.StringIO()) as out:
                stock_diff.compare(self.a, stock)
            self.assertIn(signal, out.getvalue())


if __name__ == '__main__':
    unittest.main()
