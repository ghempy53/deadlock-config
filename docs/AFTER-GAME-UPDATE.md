# After a Deadlock update

For players, close Deadlock, preserve the new stock file, check the installed build and
[review status](CONFIGS.md) before reinstalling. The [installer](../README.md) makes no backup.
An old custom file can have a stale `PGIVersion`. Steam verification can restore managed files.

## Maintainer refresh

Check for live Valve updates only on explicit request. Never schedule checks. For a hypothetical
patch or a comparison, work with supplied files and report gaps. Leave repository pins and configs alone.

1. Run `python3 utils/validate.py` before editing. It must pass. Record both SHA-256 hashes.
   Run `python3 utils/reference.py --download OLD_DIR` and repeat with `--source-dir OLD_DIR`.
   See [individual checks](../utils/README.md).
2. For a requested live audit, resolve one full GameTracking commit and one OptimizationLock commit.
   Record UTC dates, client/server versions, source revision and URLs. Check [Steam announcements](https://store.steampowered.com/feeds/news/app/1422450/?l=english)
   and [Valve changelogs](https://forums.playdeadlock.com/forums/changelog.10/) separately. The mirror may lag.
   Keep installed `steam.inf`, stock hash and renderer separate, or mark them unknown.
3. Use the [manifest](reference/sources.json) as the checklist for raw inputs. Keep a directory per pin.
   Compare both console dumps, stock file, settings and Hero Testing layouts, localization, CSS,
   presets, machine defaults and relevant module strings. Check upstream file, README, license and history.
   Verify SHA-256 on raw bytes. Check registration counts independently, including that final records have help.
4. Compare both configs against the old and candidate inputs. Replace the path placeholders below.

```sh
python3 utils/convars.py --config both diff --old-file OLD_DIR/convars.txt --new-file NEW_DIR/convars.txt
python3 utils/convars.py --config both --dump NEW_DIR/convars.txt audit --pins
python3 utils/stock_diff.py --config both --stock NEW_DIR/stock-gameinfo.gi
python3 utils/compare.py OLD_DIR/stock-gameinfo.gi NEW_DIR/stock-gameinfo.gi
python3 utils/upstream_diff.py --config both --old-file OLD_DIR/upstream-gameinfo.gi --new-file NEW_DIR/upstream-gameinfo.gi
```

Review changes in help, defaults, ranges, flags and missing names. Look for command registrations and
alternative evidence before drawing conclusions. Inspect ordered mounts, duplicate sequences, empty
sections, nested constraints, the complete stock tail, guarded sections and PGI token. Compare with
[owner decisions](CONFIGS.md). Matching PGI alone cannot establish compatibility. A discrepancy is no
reason to overwrite a setting.

## Updating the record

For an authorized refresh, revise manifest pins, counts, build, dates and hashes together. Keep historical
comparisons tied to their original windows. `upstream_commit` tracks evidence. Only advance
`upstream_adopted_commit` for a requested common adoption. Preserve rejected deltas and owner choices.

1. Update durable annotations for changed paths. Run `python3 utils/reference.py --refresh --source-dir NEW_DIR`
   or omit the directory for a requested download at the manifest pins. This regenerates all reports.
   Review the snapshot, counts, links, annotations and changed classifications. Regenerate offline with
   `python3 utils/reference.py` after further annotation edits.
2. Update the audit and current guidance. Record actual changes in [CHANGES.txt](CHANGES.txt).
   Keep proposed behavior changes separate, with a test plan.
3. Run `python3 utils/validate.py --source-dir NEW_DIR` and `git diff --check`. Explain each new or resolved
   finding by name, then record them with `--update-baseline`. Verify both config hashes and document skips. Exercise installer
   mocks for installer changes. Record Windows and game testing separately.

## Runtime checks

Restart; record observable ConVars after startup, loading a local match, changing video settings, joining online
and restarting again. Test conflicting duplicates in a separate diagnostic copy only when behavior testing is
authorized. Hidden/unqueryable variables stay unverified: silence is not proof of removal or acceptance.

Repeat the [2026-11-03 runtime probe](research/OWNER-PROBE-2026-11-03.md) after a patch. It covers two control
lines, five archived, two `cheat` and two `gameinfo_cannot_override` lines: one name per line in
`game/citadel/cfg/probe.cfg`, then `exec probe` in the Hideout and again in a matchmade game. Read
`machine_convars.vcfg` before and after with the game closed. If results differ, compare config requests, profiles, options and session type
before attributing a difference to enforcement or load order.

Check matchmaking, ability readability, camera/FOV (aspect ratio 2.54), fire/heal particles and audio cues. Measure performance
with repeated alternating runs and frame-time captures under comparable workloads. Bot/local results cannot
establish online performance because server-only settings and workload differ. No measured gain follows just
from successful loading.
