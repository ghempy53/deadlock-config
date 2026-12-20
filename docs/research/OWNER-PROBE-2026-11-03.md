# Owner runtime probe: saved values versus gameinfo (2026-11-03)

[Owner-run console queries](https://github.com/ghempy53/deadlock-config/pull/101) and saved-settings reads on the then-current 3.8 file, done the same day as the
[November 3 owner test](OWNER-TEST-2026-11-03.md) to check the third-party report in
[issue #89](https://github.com/ghempy53/deadlock-config/issues/89) against this repository's own file. One profile,
one machine, local Hideout server only. The owner pasted the console and PowerShell output into the maintenance
session; Steam IDs, player names and relay locations are deliberately left out.

## Setup

| Item | Value |
| --- | --- |
| Game build | 6842 (`GC Connection established for server version 6842`, client build 10931, revision 11196939) |
| Installed file | `game/citadel/gameinfo.gi`, SHA-256 `8c43fccb…4088b478`: both files at [PR #100](https://github.com/ghempy53/deadlock-config/pull/100) |
| Hardware | Ryzen 7 9800X3D with **8 cores and 16 logical processors** (Task Manager, so SMT is on), RTX 5070 12 GB, DX11 |
| Launch options, first run | `-dx11 -condebug -high -fullscreen -threads 16` |
| Launch options, second run | the same plus `+fps_max 0 +fps_max_ui 0` |
| Saved settings | `Steam\userdata\<id>\1422450\local\cfg\machine_convars.vcfg`, backed up before the test |
| Session | Hideout: a local listen server on the owner's PC (`127.0.0.1`, `VAC secure mode disabled`), not an online match |

## Method

1. With the game closed, read the saved values with PowerShell `Select-String` and the file's `LastWriteTime`.
2. Put one ConVar name per line in `game/citadel/cfg/probe.cfg`. Bare queries worked here. Issue #89 reported silence
   for semicolon-separated queries.
3. Launch, wait for the Hideout, run `exec probe` and copy the `[Console] name = value` replies. This build printed
   them to the console window; issue #89 reports that `-condebug` does not write them to `console.log`.
4. Quit through the menu and read the saved file again.

The 11 names were chosen so each group has a known expected value: two plain lines as a control, archived lines,
`cheat` lines and `gameinfo_cannot_override` lines. Flags for these names match the [6842 dump](https://github.com/SteamTracking/GameTracking-Deadlock/blob/fc53d8b267db6949b03d3fdb975dff4c9028f77b/DumpSource2/convars.txt). The last two also carry `cheat`.

## Results

| Group | ConVar | This file | Valve default | Saved before | Live, run 1 | Live, run 2 (launch option) | Saved after run 2 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Control | `citadel_trooper_glow_disabled` | 1 | false | not saved | **true** | true | not saved |
| Control | `r_citadel_disable_particle_lights` | true | false | not saved | **true** | true | not saved |
| `archive` | `fps_max` | 0 | 120 (stock file 400) | 1000 | **1000** | **0** | 0 |
| `archive` | `fps_max_ui` | 0 | 0 (stock file 120) | 1000 | **1000** | **0** | 0 |
| `archive` | `cam_ideallag` | 0 | 4 | 4 | **4** | 4 | 4 |
| `archive` | `cl_ragdoll_limit` | 0 | 20 | 20 | **20** | 20 | 20 |
| `archive` | `snd_mixahead` | 0.05 | 0.001 | 0.001 | **0.001** | 0.001 | 0.001 |
| `cheat` | `r_farz` | 6800 | -1 | not saved | **6800** | 6800 | not saved |
| `cheat` | `r_size_cull_threshold_shadow` | 2.4 | 0.2 | not saved | **2.4** | 2.4 | not saved |
| `gameinfo_cannot_override` | `r_texture_lod_scale` | 8 | 1 | not saved | **1** | 1 | not saved |
| `gameinfo_cannot_override` | `sc_disable_spotlight_shadows` | 1 | false | not saved | **false** | false | not saved |

The saved file was last written at 11:29:40 when the earlier November 3 session exited (the game stayed closed until
this test), again at 11:36:28 after run 1 with the same values, and at 11:40:11 after run 2 with `fps_max` and
`fps_max_ui` changed to 0. The other saved lines did not change.

## Findings

1. **All five archived names matched saved values on run 1.** The three non-FPS values also
   matched registration defaults. No run varied just the saved value or used a fresh profile.
   The [shipped guidance](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/cfg/machine_convars_default.vcfg#L6)
   distinguishes engine/system defaults and bounds from compiled mod defaults. It does not establish load order.
2. **The FPS readbacks changed after adding launch options.** Both initially read 1000.
   With `+fps_max 0 +fps_max_ui 0` both read 0, and the game saved 0 on exit. The in-game sliders cannot express
   uncapped: both are `min="60" max="1000" disableifoutofrange="true"`
   ([popup_settings.xml](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/pak01_dir/panorama/layout/popups/popup_settings.xml#L883),
   lines 883 and 920), and Valve's tooltip says to use `+fps_max` and `+fps_max_ui` for extended values
   ([citadel_main_english.txt](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/resource/localization/citadel_main/citadel_main_english.txt#L3874),
   lines 3874 and 3876). Applying a slider could reintroduce a cap.
3. **The two override-restricted names read their defaults.** This is consistent with the flags.
   The probe cannot isolate enforcement or settle the other flagged names.
4. **The controls and two other cheat-flagged lines matched the file locally.** The session did not
   enable `sv_cheats`. Online readbacks remain open. The [engine string](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/bin/win64/engine2_strings.txt#L3292)
   mentions resets at remote connection but does not specify which default will apply.
5. The earlier [owner test](OWNER-TEST-2026-11-03.md) did not record simultaneous FPS-limit readbacks.
   The saved 1000 makes the derived Hideout 1380 particularly uncertain. Neither proves presentation rate.
6. Task Manager showed 16 logical processors. This matches the number in `-threads 16`. The actual thread
   pool size and any benefit were not measured.

## Relation to issue #89

The reported pattern agrees with issue #89, which used a different build, file and session.
The issue's `fps_max` row alone was ambiguous: the Minimum Spec file
it tested sets `fps_max 0` at
[line 829](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/kaizuchanerus%20minimum%20spec/gameinfo.gi#L829)
and Valve's stock `fps_max 400` again at line 1077 of the same block. Here `fps_max` is assigned once, so a second direct assignment cannot explain the result. Other layers were not isolated. `cl_disable_ragdolls`, the issue's unexplained case, was not tested; this file requests
its default.

## Not covered

- A profile with nothing saved for the archived names.
- Online or matchmade values for any name, in particular the cheat lines.
- Other archived or flagged lines outside this sample.
- `developmentonly` names such as mip bias, texture pool and aspect ratio: issue #89 reports they print nothing or
  `Unknown command` on the retail console.
- Valve's versioned default block (stock `voice_always_sample_mic { version 2 default 0 }`) as a way for this file to
  reach existing profiles. Untested and not proposed here.
