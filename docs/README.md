# Documentation

Start with [CONFIGS.md](CONFIGS.md) for what the files are and what is still untested, or the
[complete setting reference](SETTING-REFERENCE.md) for every setting.
[Pinned sources](reference/generated/sources.md) names the build and when it was last checked.
Both configs use OptimizationLock **4.2** with the same settings. Experimental corrects comments.

## Using the configs

| Document | Purpose |
| --- | --- |
| [Install and update](../README.md) | `DeadlockConfig-Update` setup, install and self-update; add `-Ex` for experimental |
| [Current status and owner decisions](CONFIGS.md) | Provenance, owner settings, open in-game checks and structural caveats |
| [Complete reference](SETTING-REFERENCE.md) | All 855 setting paths across both configs, including disabled tweaks, engine keys and mod paths |
| [Install and rollback](INSTALL.md) | Manual install, backups, Steam restoration, launch options and saved settings |
| [In-game settings](IN-GAME-SETTINGS.md) | Saved values versus this file, textures, camera/FOV and HUD |
| [Troubleshooting](TROUBLESHOOTING.md) | Update-command errors, matchmaking, Mod Manager, HUD and ineffective settings |
| [Windows, driver and BIOS](WINDOWS11.md) | Owner baseline and evidence limits for platform tuning |
| [Stable nondefault subset](STABLE-NONDEFAULT-CONVARS.md) | Registered differences, stock matches and unknown defaults |
| [Flagged ConVars](BLOCKED-CONVARS.md) | Current `gameinfo_cannot_override` list and the lines both configs carry |

## Evidence and maintenance

| Document | Purpose |
| --- | --- |
| [Build 6913 audit](AUDIT.md) | Update history, evidence, control classifications, validation and open tests |
| [Changelog](CHANGES.txt) | Config changes since the October 27 base, newest last |
| [2026-11-03 owner test](research/OWNER-TEST-2026-11-03.md) | Hideout, Sandbox and one matchmade Street Brawl on build 6842, with log analysis |
| [2026-11-03 runtime probe](research/OWNER-PROBE-2026-11-03.md) | Five saved values, two restricted lines and frame-limit launch options in the Hideout |
| [After a patch](AFTER-GAME-UPDATE.md) | Reproducible source, default and flag refresh for both configs |
| [Maintainer guidance](../AGENTS.md) | Local skills and owner rules, with an [editing and validation checklist](CLAUDE.md) |
| [Utilities](../utils/README.md) | Commands, coverage, offline inputs, exit codes and tests |
| [Pinned sources](reference/generated/sources.md) | Links, build and check date of the pinned Valve and upstream data |
| [Source manifest](reference/sources.json) | Full commits, paths and hashes behind those links |
| [Coverage inventory](reference/coverage.json) | Every occurrence, state, source line and current config hash |

Older material (the October 3 to 27 history, frozen v1.0 to v1.4 configs, the October audits and research notes)
was removed on 2026-12-07 because it no longer describes the current files; it remains in git history and merged
pull requests.
