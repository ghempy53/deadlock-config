# The active configs

Both files replace `game/citadel/gameinfo.gi` and have **identical settings**. Both use OptimizationLock 4.2 plus the owner
settings below. This repository does not establish measured FPS gains or current matchmaking compatibility. Use the
[installer](../README.md) (`-Ex` for experimental) or [manual installation and rollback](INSTALL.md).

The [complete setting reference](SETTING-REFERENCE.md) covers every active assignment, disabled tweak, engine
section and mod path. It keeps console registration defaults, stock file assignments and upstream values apart and
records uncertainty rather than treating an inherited comment as proof.

## Current status (checked 2026-12-30 UTC)

- Both files use the **4.2 baseline adopted December 12** from
  [`3829767`](https://github.com/Sqooky/OptimizationLock/tree/3829767a256503c70fdf41994157fa328d31fd8f)
  in [PR #115](https://github.com/ghempy53/deadlock-config/pull/115). This added
  `r_citadel_shader_quality 0` and stock `phys_cull_internal_mesh_contacts 1`.
  [Only comments differ](#variant-differences). See [change history](CHANGES.txt).
- The **comparison pin** is upstream head [`9e77744`](https://github.com/Sqooky/OptimizationLock/tree/9e777449a61c23ce09e971f3833b78af54421e7d)
  (December 30). Since the adopted baseline, upstream's only `gameinfo.gi` change is `r_aspectratio`
  2.15 → 2.30 in `2358252`, skipped in [PR #117](https://github.com/ghempy53/deadlock-config/pull/117) to keep 2.54.
  The two later commits change only `launch_options.txt`, a bare list of option names that includes every option
  in the owner's launch line, and a stray help line in `convars.txt`. The engine sections match upstream.
  Alongside the owner differences below, upstream has a disabled `this_is_an_example_comment` placeholder.
- The latest public [capture](reference/sources.json) reports **6913**, source revision 11337474
  (last checked December 20 UTC).
  [Audit and proposed comment corrections](AUDIT.md) cover 16 active names flagged against gameinfo,
  four other out-of-range requests and 38 active names absent from the ConVar dump, four also in stock.
  Installed version and current in-game behavior remain unverified.
- **Owner test (2026-12-12, build 6913):** with the 4.2 file and menu Shader detail at Low, lighting looks fine;
  changing Shader detail changed the rendered result. The layout binds `r_citadel_shader_quality`.
  The owner did not report a console readback or isolate startup precedence. Menu kept at Low, matching the file ([IN-GAME-SETTINGS](IN-GAME-SETTINGS.md#video-and-textures)).
  Owner-reported, no frame-time capture.
- **Owner test (2026-11-03, build 6842):** the 3.8 file ran in the hideout and Sandbox and through one full
  matchmade Street Brawl, with the engine edits present in that file. Owner-reported,
  one session ([details](research/OWNER-TEST-2026-11-03.md)); a later Hideout probe read 1000 for both frame limits.
- In the [owner’s November 3 Hideout probe](research/OWNER-PROBE-2026-11-03.md) on 6842, five archived
  names matched saved values, two flagged ones matched registered defaults and four others matched the file.
  Both FPS limits read 0 after adding the launch options. Online values remain open.

## Owner decisions retained in both files

Upstream pulls keep every row below whatever upstream sets.

| Setting | Written intent | Evidence / limit |
| --- | --- | --- |
| `fps_max`, `fps_max_ui` | 0 / 0, uncapped | [PR #73](https://github.com/ghempy53/deadlock-config/pull/73). On the tested profile both read the saved 1000. Neither slider offers zero. Keep `+fps_max 0 +fps_max_ui 0`. The owner read and saved 0 after adding them on 2026-11-03 |
| `steam_inputhandler_enabled` | false | Same PR. Upstream writes true |
| `r_texture_stream_mip_bias` | 1 | Owner request October 27 for slightly better textures, one step up from 2 ([PR #91](https://github.com/ghempy53/deadlock-config/pull/91)); preset index 1 and the separate Medium texture control also request 1. Appearance unverified |
| `r_texture_pool_size` | 6400 MB | [PR #73](https://github.com/ghempy53/deadlock-config/pull/73); not a guarantee of physical VRAM residency or a measured gain |
| `r_texturefilteringquality` | 0, bilinear per console help | Upstream filtering kept |
| `r_texture_stream_max_resolution` | disabled | No cap requested by this line; not proof another layer cannot impose one |
| `r_particle_min_timestep` | disabled, declared default 0 | Owner bisect October 17 ([PR #70](https://github.com/ghempy53/deadlock-config/pull/70), [PR #71](https://github.com/ghempy53/deadlock-config/pull/71)): upstream's 0.00241 made fire and heal particles jagged at uncapped FPS; the owner ruled out HDR, particle texture layers, the extra Particles keys and the other simulation and timing lines in that bisect. No measured cost recorded |
| `r_aspectratio` | 2.54 | [PR #90](https://github.com/ghempy53/deadlock-config/pull/90) after deleting the FOV mod on October 27, targeting 110 FOV at slider 90 under a 16:9 model (value = 1.778 x tan(FOV/2)). Upstream writes 2.30 since `2358252` (2.15 at the 4.2 release, 2.5 before). The 16:9 model behind 2.54 is an open question ([test](IN-GAME-SETTINGS.md#camera-hud-and-input)); unmeasured in game |
| `citadel_orb_debug_draw_state` | disabled, Valve default -1 | Owner report 2026-11-03: red and green debug circles on soul orbs in Hideout practice (game module registration, online untested). Upstream 3.9 disabled it too. Owner-confirmed gone the same day |
| HUD readability block (section 3.1, 10 lines) | listed below | Owner request October 27: bigger, higher enemy health numbers and small damage numbers ([PR #95](https://github.com/ghempy53/deadlock-config/pull/95), [PR #96](https://github.com/ghempy53/deadlock-config/pull/96)). First values owner-tested. [PR #97](https://github.com/ghempy53/deadlock-config/pull/97) copied the final block to stable. Appearance pending |

The damage-number lifetime override is absent since [PR #74](https://github.com/ghempy53/deadlock-config/pull/74);
saved values and menus may still matter. The owner restored dynamic emphasis **off** in PR #96.

The owner accepts the inherited visibility and camera trade-offs (October 15).
The owner's renderer is **DX11**, selected by a Steam launch option. Vulkan keys remain inherited; no Vulkan
validation is claimed. `ForceVulkanForMapBuild` is a map-compiler key, not the game renderer selection.
The owner's launch options (2026-11-03): `-dx11 -condebug -high -fullscreen -threads 16 +fps_max 0 +fps_max_ui 0`.
Hardware: Ryzen 7 9800X3D with SMT on (8 cores, 16 logical processors), RTX 5070 12 GB, 1440p/270 Hz. A CPU
bottleneck in fights is the owner's working diagnosis, not a measurement.

### HUD readability block

| ConVar | Default | Both configs | Intended result, pending a visual check |
| --- | --- | --- | --- |
| `citadel_unit_status_max_distance_scale` | 1 | 1.3 | Larger enemy health numbers at range |
| `citadel_unit_status_offset_player_z_offset_adjustment` | 16 | 48 | Health bars and numbers higher |
| `citadel_damage_text_height_offset_near` / `_far` | 130 / 200 | 134 / 214 | Damage numbers higher, offset for the raised bar |
| `citadel_damage_text_new_bullet_offset_x` | 30 | 45 | Damage numbers further right |
| `citadel_damage_text_new_ability_offset_x` | 20 | 35 | Damage numbers further right |
| `citadel_damage_text_new_melee_offset_x` | 20 | 35 | Damage numbers further right |
| `citadel_damage_text_new_pure_offset_x` | 25 | 40 | Damage numbers further right |
| `citadel_damage_text_dynamic_emphasis` | true | false | Reduce emphasis on large hits. Exact size unknown |
| `citadel_damage_text_follow_healthbar_scale` | true | false | Keep damage text independent of health bar scale |

## Variant differences

Experimental corrects comments against build 6913. The active token stream, line numbers and disabled
settings match stable. Use the [setting reference](SETTING-REFERENCE.md) for corrections to inherited stable
comments. SHA-256 of each file follows.

| Variant | SHA-256 |
| --- | --- |
| Stable | `280706bc146fa2397ae2e7624b12c2e0d2008b4e1361c10c67a68843fc69cb23` |
| Experimental | `a60117ec0de5f7cd04af8e6e58d44f82dadc964682034f3b2c0204bfed81c467` |

## Open in-game checks

Nothing below is a requested change; each is something static review cannot settle.

| Check | Why it is open |
| --- | --- |
| A regular 6v6 match | One Street Brawl (build 6842) is documented for the older file. If matchmaking fails, see [structural caveats](#structural-caveats) |
| Fight frame times (1% lows) in a 6v6 match | No match capture exists; the CPU-bound diagnosis is unmeasured |
| 4.1 sync: hero animation on slopes and stairs, sound occlusion through walls, shooting feel and long-range visibility on local servers, shadow edges | 4.1 removed several overrides. Effective values remain unverified |
| FOV at `r_aspectratio 2.54` | 110 degrees under the 16:9 model, about 125 under a 4:3-base model; `setang` test in [IN-GAME-SETTINGS](IN-GAME-SETTINGS.md#camera-hud-and-input) |
| HUD block: health numbers at range, damage-number size and position | Current values untested |
| Mip bias 1 with menu Texture Quality Medium: sharpness and VRAM | Untested |
| 3.8 and 3.9 items: distant pop-in at `r_farz 6800`, muzzle-flash brightness, HUD layer-cache VRAM, audio crackle (`snd_diffusor_simd`), patron and walker health bars | No feedback recorded |
| Runtime probe after a patch | [AFTER-GAME-UPDATE](AFTER-GAME-UPDATE.md#runtime-checks); control for saved values, launch options and session type before attributing a change |
| Installer on Windows PowerShell 5.1 and 7 | Mock tests passed on macOS with PowerShell 7.7.1. Windows and real Steam discovery remain untested |

## Structural caveats

Both configs differ from stock in **five of seven** historically guarded engine sections: RenderSystem,
WorldRenderer, SceneSystem, Particles and, since the 3.8 sync, Engine2. This is a compatibility signal, not a
current enforcement test. The [6913 warning](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/resource/localization/citadel_main/citadel_main_english.txt#L1689)
also names Tools mode and party members. No single key is established as the cause of a refusal.
Switching between the two files does not restore stock engine sections; use Steam verification to restore stock and
follow [troubleshooting](TROUBLESHOOTING.md).

Each config sets six direct ConVar names more than once, including a repeated stock audio-pathing assignment. Some
pairs conflict, for example `sc_layer_batch_threshold_fullsort` (120 and 20) and `snd_ui_positional` (false and 1).
References keep every occurrence; engine precedence is unverified. Repeated filesystem and render-mode keys are
ordered lists and must not be collapsed.

Stable retains speculative and stale comments for provenance. The reference supersedes
unsupported assertions such as guaranteed CPU savings, last-wins duplicates, blanket cheat/development startup
acceptance or dump absence proving removal.

## Comparing and testing

```sh
python3 utils/compare.py                 # stable versus experimental
python3 utils/validate.py                # offline, includes inherited strict findings
```

Static comparisons show written assignments, not values after startup, menu changes or server replication.
For a test, record the game build, renderer, mods, saved video settings, config hash, frame-time capture and
scenario. Restart between files, alternate runs and repeat the same route. A bot or Sandbox result cannot establish
online fight performance because server-only settings and workload differ. See the
[refresh procedure](AFTER-GAME-UPDATE.md).
