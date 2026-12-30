# Editing and validation

[AGENTS.md](../AGENTS.md) holds the shared repository rules and links the recipes in `.agents/skills`. Claude imports it
via `.claude/CLAUDE.md` and reaches the same recipes through links in `.claude/skills`. Claude's
[hooks](../.claude/settings.json) cover selected structural checks only. Run the checks below yourself.

## Before editing

- Read the relevant [owner decisions](CONFIGS.md) and Git history. Capture the current diff and both config
  hashes (`shasum -a 256 *-config/gameinfo.gi`). Run `python3 utils/validate.py`. It must pass. For the
  ConVar and stock audits run `python3 utils/reference.py --download DIR`, then `validate.py --source-dir DIR`.
- Compare the variants with `python3 utils/compare.py`. It reports differences, so inspect the output.
  A clean comparison doesn't establish byte identity. Compare against supplied stock or upstream files with
  the [utilities](../utils/README.md). Avoid commands that default to live branches for routine work.

## Record an authorized edit

1. Edit only the requested behavior. Preserve formatting, repeated keys and order, disabled examples, stock
   tail, mod paths and engine sections outside scope. Keep prose comments free of double quotes for the
   historical Mod Manager parser issue. Explain the intended result, trade-off and how to undo the edit.
2. Append a dated [changelog](CHANGES.txt) entry for config changes. Use experimental line numbers, for example

   ```text
   TITLE (YYYY-MM-DD)
     line 123   name    "old"  ->  "new"
     Why: source, rationale and caveat.
     Untested in game: observation needed.
     Line numbers unchanged.
   ```

   Describe shifted lines when applicable. Use `line --` for removals. Repair stale experimental references
   with `python3 utils/check.py --config experimental --fix` and review each repair. Stable-only edits get a
   `STABLE:` entry without numbered rows. Update CONFIGS.md for changed decisions, status, hashes or divergence.
   When the settings of the variants diverge, correct each claim that they match. Find them with
   `grep -nEi 'identical|same settings|only comments|match stable' docs/*.md *-config/gameinfo.gi`.
   Preserve the untouched variant and dated history.
3. Maintain durable annotations in `docs/reference/{core,rendering,runtime}.json`. Keep dated evidence tied
   to its tested build. After adding or removing a setting run `python3 utils/reference.py --refresh`, which fetches
   the pinned files. Otherwise regenerate all reports offline with `python3 utils/reference.py`. For new evidence pins
   follow [source refresh](AFTER-GAME-UPDATE.md). Fix source data or generators instead of hand-editing outputs.
4. Replace superseded current guidance. Use Git and merged PRs for old versions. Keep the root README short.
   State pins, builds and check dates only in `sources.json` and current status only in CONFIGS.md. Link to them
   elsewhere. Keep dates out of headings, since they become link anchors.
   Preserve Windows PowerShell 5.1 compatibility and ASCII when editing the installer.

## Verify and report

Run `python3 utils/validate.py` again, inspect the diff and run `git diff --check`. Fix each `NEW` finding. If the
requested change causes it, accept it with `--update-baseline`, review the `known-findings.txt` diff and report it by
name. Never accept an unexplained finding to get a pass. Disclose missing inputs and skipped checks. Verify hashes
for untouched variants. Separate static findings from observed behavior. For a requested PR see
[Publish](../AGENTS.md#publish).
