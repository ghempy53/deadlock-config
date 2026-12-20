# Owner test of the 3.8 configs (2026-11-03)

Owner-reported session on the stable file after the OptimizationLock 3.8 sync
([PR #99](https://github.com/ghempy53/deadlock-config/pull/99)), reviewed from console output the owner pasted into
the maintenance session. Stable and experimental were byte-identical (SHA-256 `8c43fccb…4088b478`), as of [PR #100](https://github.com/ghempy53/deadlock-config/pull/100). Nothing here was reproduced by the audit; it is one session, not a benchmark. Steam IDs, player names,
match IDs and relay locations from the log are deliberately left out.

## Setup

| Item | Value |
| --- | --- |
| Game build | 6842: game coordinator `server version 6842`, client build 10931, match server build 10932, source revision 11196939 |
| Valve data for that build | [GameTracking fc53d8b](https://github.com/SteamTracking/GameTracking-Deadlock/tree/fc53d8b267db6949b03d3fdb975dff4c9028f77b): stock `gameinfo.gi` hash-identical to the pinned 6814 file (`a79f1382…`); ConVar dump identical to build 6841's (`7607b81b…`), which changes nothing either config sets. 6814 was the repository pin at the time |
| Renderer | DX11, confirmed by `CTextureManagerDx11` in the log |
| Frame limit | Saved 1000, file requests 0. A later Hideout run read 1000 ([runtime probe](OWNER-PROBE-2026-11-03.md)); `LowLatencySleep` in the frame report does not isolate Reflex behavior |
| Sessions | Hideout with bots, Sandbox (`new_player_basics`), then one matchmade Street Brawl (`dl_midtown`, about 20 minutes) |

## Results

| Check | Result | Evidence in the log |
| --- | --- | --- |
| Launch and local maps | Hideout and Sandbox load and run | Normal `GameInProgress` on both local servers |
| Matchmaking with the 3.8 engine edits (`DefensiveConCommands 0`, `MinDXLevel 80`) | Accepted for Street Brawl: queued, matched, connected through Valve's relay network (44 ms primary, 46 ms backup) and played the full match | `StartMatchmaking`, `Lobby … created`, `Connected to` the match server, `GameInProgress` |
| Index-buffer pool | Consistent with `RenderSystem/IndexBufferPoolSizeMB 128`. The reported resize began at 134.22 MB, which is 128 MiB (stock 32 would be 33.55 MB). It doubled once to 268.44 MB when the hideout loaded every hero model; the vertex-buffer pool grew 8.39 → 16.78 → 33.55 MB | `Resizing IBPool from 134.22 MB -> 268.44 MB` |
| Rejected or unknown settings | Not checked: the pasted output starts after the point where the game reports settings it refuses | n/a |

### Frame times

Frame counts come from the game's own reports. Hideout and Sandbox are near-empty local scenes, so their numbers say
nothing about fight performance. The Hideout estimate conflicts with the later 1000 readback. Treat all figures as
telemetry estimates. The reported lows are close to 1000 divided by the listed P99 times in ms.
The original calculation method is unverified.

| Session | Length | Estimated FPS | Reported 1% low | Frame time avg / P99 |
| --- | --- | --- | --- | --- |
| Hideout (first session) | 185 s | 1380 | 525 | 0.72 / 1.91 ms |
| Sandbox | 71 s | 956 | 427 | 1.05 / 2.34 ms |
| Street Brawl, 0–5 min | 305 s | about 492 | not captured | not captured |
| Street Brawl, 5–10 min | 300 s | about 588 | not captured | not captured |
| Street Brawl, 10–15 min | 300 s | about 609 | not captured | not captured |
| Street Brawl, 15–20 min | 300 s | about 644 | not captured | not captured |

The Street Brawl rows are derived from the periodic telemetry lines (`Sending vprof lite summary to server` with
150,175 / 326,702 / 509,401 / 702,512 frames at 305 / 605 / 905 / 1205 s), assuming the counts are cumulative from the
start of the match. That gives about 583 FPS over 20 minutes. Two windows include time the owner was tabbed out, which
may affect them. The end-of-match report with 1% lows and the frame-time breakdown was not captured.

### Log patterns and limits

The owner tabbed out to copy logs. Present waits, reprediction and two clamped frames over 200 ms
coincided with focus changes. Three tick corrections occurred during Hideout load and five near match
respawns. The report also records four hit mismatches, command sequence warnings, a relay migration,
a missing `citadel_allow_pausing` registration and resource warnings. There was no stock control to
attribute these events to a setting, the network or game content.

## Follow-up: soul-orb debug drawing

A screenshot from the same day showed red and green circles following soul orbs in the hideout soul-confirm
practice; the owner saw them only there, not in the Street Brawl. The suspected trigger was `citadel_orb_debug_draw_state 1`
(Valve: set to non-zero to draw state of orb), a game-module setting from OptimizationLock. Remote behavior is unknown. It most likely became visible when 3.8 set `debug_draw_enable` back to its default true; that link is
inference. The line was commented out in both configs the same day ([PR #103](https://github.com/ghempy53/deadlock-config/pull/103)). After
installing that stable file, the [owner confirmed](https://github.com/ghempy53/deadlock-config/pull/104) the circles are gone from the soul-confirm practice.

## Not covered

- A regular 6v6 match, where the owner's diagnosis places CPU-bound fight drops.
- 1% lows and the frame-time breakdown for a match.
- Any comparison with the 3.7.1-based file or stock; no A/B was run.
- Visual checks the 3.8 sync asked for (distant pop-in at 6800, muzzle-flash brightness, light-sensitivity option,
  HUD cache VRAM) and owner feedback on aspect ratio 2.54, mip bias 1 or the HUD readability block. The session ran
  with all of them; no observation about them was reported.
