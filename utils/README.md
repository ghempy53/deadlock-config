# Repository utilities

Use Python 3.9+ with the standard library from the repository root. On Windows substitute `py -3`.
These tools examine declarations. Only runtime tests can establish acceptance, precedence or performance.

## Everyday work (offline)

```sh
python3 utils/reference.py --lookup r_aspectratio
python3 utils/reference.py --lookup ConVars/rate/min
python3 utils/reference.py --lookup FileSystem/SearchPaths/Game
python3 utils/compare.py
python3 utils/validate.py
```

The lookup prints one exact setting, including disabled and repeated occurrences, registered defaults,
stock and upstream, assessments, owner evidence and tests. It renders from the working files, snapshot and
annotations. A miss is limited to the [project inventory](../docs/SETTING-REFERENCE.md). For a new path
refresh the snapshot and annotations. `compare.py` groups normalized active ConVar changes, then shows
ordered changes including section boundaries, empty sections, disabled examples and raw value spelling.
It accepts two file paths. Use Git diff for prose, formatting and byte changes.

**`validate.py` exits 0 on clean main.** It runs the commands below, checks the config hashes in
[CONFIGS.md](../docs/CONFIGS.md#variant-differences) and local Markdown links, then compares every diagnostic with
[known-findings.txt](known-findings.txt). It prints only `NEW` and `resolved` ones. `--verbose` adds the full output.
Without raw inputs it skips the ConVar and stock audits and says so. Run Git checks separately. GitHub runs it with
both audits on every pull request and on `main` ([workflow](../.github/workflows/validate.yml)).

```sh
python3 utils/check.py --verbose
python3 utils/compare.py
python3 utils/reference.py --check
python3 -m unittest discover -s utils/tests
git diff --check
```

- A finding is new when its setting, value, message or number of occurrences changes. Shifted line numbers and
  reworded advice are not new. Each changed entry in a differing engine section counts separately.
- `--update-baseline` records the findings of the checks that ran. Skipped audits keep their entries, so pass
  `--source-dir DIR` after a config or evidence change. Review the diff. Every added line is a finding you accept.
- `check.py` errors, wrong config hashes, stale output, failed tests and broken links always fail.

- `check.py` checks KeyValues structure, line quote parity, duplicate assignments and experimental
  changelog references. It prints errors and a warning count. `--verbose` lists the warnings: duplicates,
  double quotes in comment prose and tweaks without a default tag. Odd quotes have caused historical
  Mod Manager trouble. A disabled setting's value and quoted default tags count as data, not prose. Strict
  mode promotes duplicate diagnostics to errors. The exact stock pair of `snd_steamaudio_enable_pathing`
  zeros in the tail stays inventoried.
- `python3 utils/check.py --config experimental --fix` repairs only stale `line N` references in
  [CHANGES.txt](../docs/CHANGES.txt). Review the changes. Ambiguous repairs remain errors.
  Claude hooks run selected checks. Codex must run validation directly.
- Optional installer tests use `pwsh -NoProfile -NonInteractive -File utils/tests/installer.ps1`
  or `powershell.exe` on Windows. They use temporary files and mock downloads, Steam and process discovery.
  They cannot validate a real Windows installation.

## Upstream check

```sh
python3 utils/sync.py                    # verdict, changed settings and drafts for the live OptimizationLock head
python3 utils/sync.py --record           # also record a setting change: pins, reference, CHANGES entry, validation
python3 utils/sync.py --valve            # first compare the pinned Valve files with the mirror head, only on request
python3 utils/sync.py --valve --record   # repin a changed Valve capture and validate, leaving upstream alone
```

| Verdict | Meaning |
| --- | --- |
| `UP TO DATE` | The head is still the comparison pin |
| `NO GAMEINFO CHANGE`, `COMMENTS ONLY` | New commits, but no setting changed. Nothing to adopt or record |
| `KEEP OURS` | Upstream changed settings, but none to adopt |
| `DECIDE` | A config still has a value that upstream changed, or a merge replaced an owner decision |
| `ADOPTED` | Both configs took what they should |

The [recipe](../.agents/skills/upstream-sync/SKILL.md) has the next step for each.
A value counts as ours when it differs from upstream at both pins, or when the setting is in the
[owner decisions](../docs/CONFIGS.md#owner-decisions-retained-in-both-files). Comparing with `origin/main` separates
values adopted on this branch from values that were already there.

`--record` writes `sources.json`, the generated reference and `CHANGES.txt`, never a config. Run it on a branch that
starts from current `main`. It writes nothing for commits that change no setting. The comparison pin stays, so the next
check lists them again. When a pinned file changed, it also downloads the pins and runs the ConVar and stock audits.
The PR body, those files and a changed Valve capture stay in the ignored `utils/.cache/`. Valve is contacted only with
`--valve`. Its verdict is `VALVE UNCHANGED` or `VALVE CHANGED`. A repin reads the build, revision, capture time, counts and
hashes from the capture. Reviewing what changed is part of the [refresh procedure](../docs/AFTER-GAME-UPDATE.md).

## Evidence and regeneration

```sh
python3 utils/reference.py                     # regenerate all outputs offline
python3 utils/reference.py --check             # detect stale outputs without writing
python3 utils/nondefaults.py --stdout          # stable report only
python3 utils/nondefaults.py --check
python3 utils/reference.py --download DIR      # fetch the pinned files, for example into utils/.cache/pins
python3 utils/validate.py --source-dir DIR     # complete offline checks with all pinned files
```

`--download` reads only the commits in the manifest, so it isn't a live Valve check. It verifies every SHA-256, skips
files already there and writes nothing after a failed transfer. It refuses a directory with a different version of a
file. Keep one directory per pin.

[Sources](../docs/reference/sources.json) records current filenames, repository paths, full commits, build,
source revision, registration counts and SHA-256 values. URLs derive from the commits and paths. The generated
[pinned sources](../docs/reference/generated/sources.md) page is the only one that repeats a pin, build or date.
`reference.py --check --source-dir DIR` verifies the bytes of all `files` and `supplementary_evidence`, stored
under their manifest names, and rebuilds the snapshot in memory for comparison. Historical `comparison` hashes
are separate. Without raw files, checks establish internal consistency only. The installer uses the exact config
hashes in `coverage.json`. Regenerate it after **any** config edit, including comments.

The generator updates the [subsystem pages](../docs/SETTING-REFERENCE.md), coverage, blocked list and
[stable report](../docs/STABLE-NONDEFAULT-CONVARS.md) together. Edit durable JSON annotations, never
generated prose. The snapshot records the pinned file hashes. After a pin moves to a commit with identical files,
plain `reference.py` updates the page offline. Changed files need `--refresh`.
`nondefaults.py` uses the same snapshot. It separates unknown defaults before comparing stock. Repeats count
separately. Its optional `--ref`, `--upstream-ref`, `--date`, `--build` and paired `--dump FILE --stock FILE`
verify the reviewed pin. They cannot relabel another build. Compare candidate evidence separately before
changing the manifest.

## Pinned audits and comparison

```sh
python3 utils/convars.py --config both --dump DIR/convars.txt lookup fps_max 'citadel_damage_text_*'
python3 utils/convars.py --config both --dump DIR/convars.txt audit --pins
python3 utils/convars.py --config both diff --old-file OLD_DUMP --new-file NEW_DUMP
python3 utils/stock_diff.py --config both --stock DIR/stock-gameinfo.gi
python3 utils/upstream_diff.py --config both --old-file OLD_GI --new-file NEW_GI
python3 utils/compare.py stable-config/gameinfo.gi DIR/upstream-gameinfo.gi
```

`check.py`, `convars.py`, `stock_diff.py` and `upstream_diff.py` default to both configs. Select
`--config stable|experimental|both` before a ConVar subcommand. The full dump lookup supports globs and separates enum names from registration flags.
The example also finds local `citadel_damage_text_batching_window_ability` and exits 1 because the dump lacks it.
The audit checks direct ConVars through the end of the file, including after the banner. The inherited
tail begins at the nested `rate` constraints. Nested fields are metadata. Review sections and the complete
tail with the stock comparison. Use `compare.py` as well for disabled examples and raw differences.

- Active `gameinfo_cannot_override` and invalid or out-of-bounds numeric requests are errors. Missing names,
  stale default tags, game-module warnings and archived nondefaults require review. `--pins` lists requests
  equal to registered defaults. A matching value does not imply redundancy.
- Stock top-level drift and changes to the seven sections named by the matchmaking message are errors.
  Other section and stock ConVar differences can warn. Owner FPS zeros are deliberate. Mounts, constraints
  and repeated values matter. No tool picks a runtime winner or authorizes changes.
- Diagnostic errors and failed lookups exit nonzero. A comparison can succeed while reporting differences.
  Malformed inputs fail. Even a well-formed excerpt can be incomplete. Only a full manifest check verifies
  pinned bytes. The parser supports repository KeyValues syntax, not includes, conditionals or escaped
  quotes. Disabled candidates are whole-line `// key "value"` examples or numeric/boolean equivalents.

## Explicit research only

Follow [the refresh procedure](../docs/AFTER-GAME-UPDATE.md). Commands without local inputs can fetch
moving branches. Only check Valve updates on request. Never schedule checks.

```sh
python3 utils/convars.py --config both diff OLD_SHA NEW_SHA
python3 utils/upstream_diff.py --config both --from OLD_SHA --to NEW_SHA
python3 utils/reference.py --refresh                  # download and verify manifest sources
python3 utils/reference.py --refresh --source-dir DIR # verify local inputs instead
```

Use full commits. Omitted upstream `--from` reads `upstream_adopted_commit` from the manifest. Omitted
`--to` fetches main. The separate `upstream_commit` is the reference comparison pin. A comparison does
not advance either. Download helpers cache files in ignored `utils/.cache/`. Use `--refresh` for mutable
refs. Reference refresh reads the exact pinned URLs or local bytes and never selects a new head.
