# Troubleshooting

Start by recording the game build, installed config revision, renderer, launch options, mods and the exact error.
Reproduce with current stock files and mods temporarily moved to a backup directory before attributing a symptom to
a tweak. The [setting reference](SETTING-REFERENCE.md) separates intended values from verified behavior.

## Console messages and startup failures

A gameinfo/KeyValues parse error is direct evidence to inspect the installed file. Response-rule warnings, missing
clips, Panorama CSS warnings and localization messages can come from Valve content or mods; their presence alone
neither implicates nor clears the config. Compare the same launch with current stock and without mods.

Run `python3 utils/check.py --config both` on the repository copy. This checks syntax and comment compatibility,
not whether the installed game accepts a value. `--verbose` lists the warnings. Duplicate warnings describe existing
assignments; do not remove them just to silence the validator. Preserve the original file for diagnosis.

## Update command errors

Messages from [`DeadlockConfig-Update`](../README.md):

| Message | Cause |
| --- | --- |
| `Deadlock (game\citadel folder) not found in any Steam library.` | The script did not find the expected folder in the Steam library paths it could read. |
| `Multiple Deadlock folders found` | Use Steam’s Browse button to identify the active folder and [install manually](INSTALL.md). |
| Missing, invalid or mismatched SHA-256 | The config download and coverage inventory must agree before copying. Retry at a resolved revision. Maintainers should regenerate coverage and check the raw bytes. |
| `Self-update requires the standalone` | Use the README setup. Self-update is for the standalone helper file. |
| A 404 error | Check the requested repository, revision and path. |
| `Could not resolve main to a commit` (warning) | The API was unreachable, rate limited, or returned an invalid SHA. The install uses the branch URL with unknown cache age. |
| `A parameter cannot be found that matches parameter name ...` | The option is unavailable in this copy, or was removed. The command accepts only `-Ex` and `-SelfUpdate`. To refresh the command, run `DeadlockConfig-Update -SelfUpdate` (or repeat step 1 of the README) and open a new terminal. |
| `Download is not a gameinfo.gi` | The download failed the basic content checks. The installed file was not copied over. |
| Access denied or copy verification failed | The copy did not complete successfully. Check permissions, file attributes and available space, then restore your backup if needed. |
| `Deadlock is running` (warning) | The file was installed. Restart the game to load it. |

## Matchmaking refuses with `Citadel_StartMatchmaking_UnverifiedPGI`

Both configs inherit differences from stock engine sections, and neither is a stock-section fallback. Restore
current stock via Steam file verification, restart, and reproduce with mods isolated. A stock comparison can identify drift but does
not establish which differences a particular client currently rejects; the repository's tools run no matchmaking test.

The [6913 warning text](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/resource/localization/citadel_main/citadel_main_english.txt#L1689)
also covers Tools mode and **any party member**. Check those first. If current stock works, record the exact
differences. The 3.8 changes to `Engine2/DefensiveConCommands` and `RenderSystem/MinDXLevel` are two possible
variables for a separately authorized diagnostic copy. The 6842 Street Brawl succeeded with both present.
That result does not predict a current 6v6 connection.

## Deadlock Mod Manager fails to read the file

Repository history associates odd double-quote counts in comments with this manager's parser failures. The current
files pass the repository's parity check; this is not a test of every manager version.

Deadlock Mod Manager merged a fix titled *preserve custom gameinfo search paths*
([PR #1271](https://github.com/deadlock-mod-manager/deadlock-mod-manager/pull/1271), November 7) after [v2.3.0](https://github.com/deadlock-mod-manager/deadlock-mod-manager/releases/tag/v2.3.0)
(November 1), still the latest stable release checked December 20 UTC. These configs add `citadel/custom` and `citadel/addons` mounts, so
compare `Get-FileHash -LiteralPath .\gameinfo.gi -Algorithm SHA256` in the game's `game\citadel` folder before
and after a modded launch. If it changed, preserve both copies and inspect SearchPaths. Rerunning the installer
would overwrite the evidence.

## Grey or incorrectly colored HUD, missing indicators, or broken mods

The configs mount `citadel/custom` and `citadel/addons` before the base `citadel` content. A mod carrying an older
HUD stylesheet (for example `panorama/styles/citadel_base_styles.vcss_c`) or hero particle can therefore change the
HUD or hide an indicator after a game update.

1. Close the game and back up the mod directories and any manually added loose files.
2. Move known custom overrides out of the mounted paths and restore current stock game files. Avoid moving the
   entire `panorama` directory: it can contain required game assets.
3. Reproduce, then restore mods in halves to isolate the offending package. Keep the game build and config fixed.
4. If the symptom persists with stock and without mods, preserve logs and investigate the game/driver separately.

Steam verification restores managed files; it should not be treated as proof that all extra overrides were removed.

## Stutter, unexpected FPS, or a setting that appears ineffective

Check the actual renderer and running values before editing. Inspect again after loading a local match, joining an
online match, changing the video menu and restarting: duplicates, saved settings, server synchronization and flags
may matter, but their precedence is not established by this repository's text parsers. A name absent from one dump
is unresolved, not proven removed. Never interpret an offline bot FPS improvement as an online result.

To read running values, put one ConVar name per line in `game/citadel/cfg/probe.cfg`, run `exec probe` and read
the `[Console] name = value` replies. Issue #89 reported silence for semicolon-separated queries. The owner’s 2026-11-03 observations were local
([runtime probe](research/OWNER-PROBE-2026-11-03.md)):
- Five `archive` names matched `machine_convars.vcfg`. For the frame limit, use the
  launch options `+fps_max 0 +fps_max_ui 0`; the menu sliders stop at 1000.
- Two `gameinfo_cannot_override` names read their registered defaults. Current enforcement remains untested.
- Separately, [issue #89](https://github.com/ghempy53/deadlock-config/issues/89) reported silence or `Unknown command` for restricted names. This cannot establish removal or effect.

Keep the owner's uncapped DX11 setup. Renderer and OS tuning are covered, with evidence limits, in
[INSTALL.md](INSTALL.md) and [WINDOWS11.md](WINDOWS11.md).
