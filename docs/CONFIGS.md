# The active configs

Both files replace `game/citadel/gameinfo.gi` and are **byte-identical**: OptimizationLock 4.1 plus the owner
settings below. This repository does not establish measured FPS gains or current matchmaking compatibility. Use the
[installer](../README.md) (`-Ex` for experimental) or [manual installation and rollback](INSTALL.md).

The [complete setting reference](SETTING-REFERENCE.md) covers every active assignment, disabled tweak, engine
section and mod path. It keeps console registration defaults, stock file assignments and upstream values apart and
records uncertainty rather than treating an inherited comment as proof.

## Current status (checked 2026-12-07)

- **Both configs:** OptimizationLock **4.1**, pinned to `main` @
  [`895b7d43ff35ce7dd7f1eeb900fd0fb20988a755`](https://github.com/Sqooky/OptimizationLock/tree/895b7d43ff35ce7dd7f1eeb900fd0fb20988a755)
  (4.1 landed in [`ff494a9`](https://github.com/Sqooky/OptimizationLock/commit/ff494a9732b94ec84a1228ddfe1f475d93cb9aaf);
  `895b7d4` only deletes addon files), synced November 30 with every owner setting below kept. SHA-256
  `4bb243245fcb9abbb4f4f6b7e3a66d416c628ed9993fa002f65945138c6f862b` for both. Earlier syncs (3.8, 3.9, 4.0) and the
  owner changes since October 27 are in the [changelog](CHANGES.txt).
- **Upstream:** `main` is still `895b7d4` on December 7 and `upstream_diff.py` reports its `gameinfo.gi`
  byte-identical, so there is nothing to sync. `compare.py` against upstream 4.1 shows only the owner settings below.
  GitHub redirects the repository to `Sqooky/Sqooky-configs-or-Optimizationlock`; both names resolve and the tools work.
- **Valve data:** pinned to build **6899**, source revision **11312395** (third-party
  [SteamTracking mirror commit 741383d8ab9953c63d42ebff59b51ea180805e1f](https://github.com/SteamTracking/GameTracking-Deadlock/tree/741383d8ab9953c63d42ebff59b51ea180805e1f),
  December 7; repinned from build 6864). The stock `gameinfo.gi` and `PGIVersion` are unchanged since build 6863,
  whose stock-tail rate minimum (133120) both configs carry. Since build 6864 the dump added 34 ConVars, changed 15
  and lacks 2; the only one either config sets is `citadel_hud_objective_health_debug_show_midboss`, flagged
  `gameinfo_cannot_override` since build 6882 and written at its default `false`, so nothing changes. Checks at the
  pin: `convars.py audit` 20 errors and 137 warnings per config, `stock_diff.py` 5 errors and 4 warnings per config,
  all existing findings. Annotation evidence links citing older captures (`e95b323`, `8e7a86a`) record what they were
  researched against; every name they describe is unchanged at this pin.
- **Game updates since November 20:** Valve's Steam News posts of November 26 to 30 (Thanksgiving event, Sandbox
  bot drills, economy rework, balance) mention nothing on rendering, performance, renderer, Reflex, networking,
  anti-cheat, mods or gameinfo. Valve's matchmaking-block message is unchanged, no new `gameinfo_cannot_override`
  sweep touched these configs, and no upstream issue reports bans or matchmaking rejections. Nothing here calls for
  a config change.
- **Owner test (2026-11-03, build 6842):** the 3.8 file ran in the hideout and Sandbox and through one full
  matchmade Street Brawl, so matchmaking accepted the current engine-section edits for that mode. Owner-reported,
  one session ([details](research/OWNER-TEST-2026-11-03.md)); the session was capped at 1000 FPS by the saved value.
- **Owner runtime probe (2026-11-03, build 6842):** a value saved in `machine_convars.vcfg` overrides this file for
  `archive` ConVars, two `gameinfo_cannot_override` lines read Valve's defaults, and plain and `cheat` lines apply
  in a local session (online untested). Uncapped FPS needs the launch options `+fps_max 0 +fps_max_ui 0`
  ([details](research/OWNER-PROBE-2026-11-03.md)).

## Owner decisions retained in both files

Upstream pulls keep every row below whatever upstream sets.

| Setting | Written intent | Evidence / limit |
| --- | --- | --- |
| `fps_max`, `fps_max_ui` | 0 / 0, uncapped | [PR #73](https://github.com/ghempy53/deadlock-config/pull/73). Both are archived: a saved value wins, and the menu sliders stop at 1000. The owner's profile needs Steam launch options `+fps_max 0 +fps_max_ui 0` (owner-tested 2026-11-03; the game then saves 0) |
| `steam_inputhandler_enabled` | false | Same PR. Upstream writes true |
| `r_texture_stream_mip_bias` | 1 | Owner request October 27 for slightly better textures, one step up from 2 ([PR #72](https://github.com/ghempy53/deadlock-config/pull/72)); Valve's preset 1 (Medium) also requests 1. Untested in game |
| `r_texture_pool_size` | 6400 MB | [PR #73](https://github.com/ghempy53/deadlock-config/pull/73); not a guarantee of physical VRAM residency or a measured gain |
| `r_texturefilteringquality` | 0, bilinear per console help | Upstream filtering kept |
| `r_texture_stream_max_resolution` | disabled | No cap requested by this line; not proof another layer cannot impose one |
| `r_particle_min_timestep` | disabled, declared default 0 | Owner bisect October 17 ([PR #70](https://github.com/ghempy53/deadlock-config/pull/70), [PR #71](https://github.com/ghempy53/deadlock-config/pull/71)): upstream's 0.00241 made fire and heal particles jagged at uncapped FPS; HDR, particle texture layers, the extra Particles keys and the other simulation and timing lines were ruled out. No measured cost recorded |
| `r_aspectratio` | 2.54 | Owner request October 27 after deleting the FOV mod: the 110 FOV equivalent with the in-game slider at 90 (value = 1.778 x tan(FOV/2)). Upstream writes 2.5. The 16:9 model behind 2.54 is an open question ([test](IN-GAME-SETTINGS.md#camera-hud-and-input)); untested in game |
| `citadel_orb_debug_draw_state` | disabled, Valve default -1 | Owner report 2026-11-03: red and green debug circles on soul orbs in the hideout soul-confirm practice (server-side, local servers only). Upstream 3.9 disabled it too. Owner-confirmed gone the same day |
| HUD readability block (section 3.1, 10 lines) | listed below | Owner request October 27: bigger, higher enemy health numbers and small damage numbers ([PR #95](https://github.com/ghempy53/deadlock-config/pull/95), [PR #96](https://github.com/ghempy53/deadlock-config/pull/96)). First values owner-tested; current values untested in game |

The damage-number lifetime override is absent since [PR #74](https://github.com/ghempy53/deadlock-config/pull/74);
saved and menu values still apply, and other inherited damage/HUD lines remain.

The owner's renderer is **DX11**, selected by a Steam launch option. Vulkan keys remain inherited; no Vulkan
validation is claimed. `ForceVulkanForMapBuild` is a map-compiler key, not the game renderer selection.
The owner's launch options (2026-11-03): `-dx11 -condebug -high -fullscreen -threads 16 +fps_max 0 +fps_max_ui 0`.
Hardware: Ryzen 7 9800X3D with SMT on (8 cores, 16 logical processors), RTX 5070 12 GB, 1440p/270 Hz. A CPU
bottleneck in fights is the owner's working diagnosis, not a measurement.

### HUD readability block

| ConVar | Default | Both configs | Purpose |
| --- | --- | --- | --- |
| `citadel_unit_status_max_distance_scale` | 1 | 1.3 | Larger enemy health numbers at range |
| `citadel_unit_status_offset_player_z_offset_adjustment` | 16 | 48 | Health bars and numbers higher |
| `citadel_damage_text_height_offset_near` / `_far` | 130 / 200 | 134 / 214 | Damage numbers higher, offset for the raised bar |
| `citadel_damage_text_new_bullet_offset_x` | 30 | 45 | Damage numbers further right |
| `citadel_damage_text_new_ability_offset_x` | 20 | 35 | Damage numbers further right |
| `citadel_damage_text_new_melee_offset_x` | 20 | 35 | Damage numbers further right |
| `citadel_damage_text_new_pure_offset_x` | 25 | 40 | Damage numbers further right |
| `citadel_damage_text_dynamic_emphasis` | true | false | Damage numbers small: no 150% pop on big hits |
| `citadel_damage_text_follow_healthbar_scale` | true | false | Damage numbers do not grow with the bigger health bar |

## Variant differences

None. New experiments start from the shared file, target `experimental-config/gameinfo.gi` and get a dated
[changelog](CHANGES.txt) entry.

## Open in-game checks

Nothing below is a requested change; each is something static review cannot settle.

| Check | Why it is open |
| --- | --- |
| A regular 6v6 match | Only one Street Brawl (build 6842) has run with the engine-section edits. If matchmaking fails, see [structural caveats](#structural-caveats) |
| Fight frame times (1% lows) in a 6v6 match | No match capture exists; the CPU-bound diagnosis is unmeasured |
| 4.1 sync: hero animation on slopes and stairs, sound occlusion through walls, shooting feel and long-range visibility on local servers, shadow edges | IK, foot-lock and occlusion run again since November 30 |
| FOV at `r_aspectratio 2.54` | 110 degrees under the 16:9 model, about 125 under a 4:3-base model; `setang` test in [IN-GAME-SETTINGS](IN-GAME-SETTINGS.md#camera-hud-and-input) |
| HUD block: health numbers at range, damage-number size and position | Current values untested |
| Mip bias 1 with menu Texture Quality Medium: sharpness and VRAM | Untested |
| 3.8 and 3.9 items: distant pop-in at `r_farz 6800`, muzzle-flash brightness, HUD layer-cache VRAM, audio crackle (`snd_diffusor_simd`), patron and walker health bars | No feedback recorded |
| Runtime probe after a patch | [AFTER-GAME-UPDATE](AFTER-GAME-UPDATE.md#runtime-checks); a change means precedence or enforcement changed |
| Installer on Windows PowerShell 5.1 and 7 | Reviewed statically only |

## Structural caveats

Both configs differ from stock in **five of seven** historically guarded engine sections: RenderSystem,
WorldRenderer, SceneSystem, Particles and, since the 3.8 sync, Engine2. This is a compatibility signal, not a
current enforcement test. `Engine2/DefensiveConCommands 0` (stock 1; no upstream rationale; consumer unresolved) and
`RenderSystem/MinDXLevel 80` (consumer unresolved) are the first lines to revert if a config fails to connect.
Switching between the two files does not restore stock engine sections; use Steam verification to restore stock and
follow [troubleshooting](TROUBLESHOOTING.md).

Each config sets six direct ConVar names more than once, including a repeated stock audio-pathing assignment. Some
pairs conflict, for example `sc_layer_batch_threshold_fullsort` (120 and 20) and `snd_ui_positional` (false and 1).
References keep every occurrence; engine precedence is unverified. Repeated filesystem and render-mode keys are
ordered lists and must not be collapsed.

Inherited inline comments are provenance and include speculative or stale claims. The reference supersedes
unsupported assertions such as guaranteed CPU savings, last-wins duplicates, blanket cheat/development startup
acceptance or dump absence proving removal.

## Comparing and testing

```sh
python3 utils/compare.py                 # stable versus experimental
python3 utils/check.py --config both
python3 utils/reference.py --check
```

Static comparisons show written assignments, not values after startup, menu changes or server replication.
For a test, record the game build, renderer, mods, saved video settings, config hash, frame-time capture and
scenario. Restart between files, alternate runs and repeat the same route. A bot or Sandbox result cannot establish
online fight performance because server-only settings and workload differ. See the
[refresh procedure](AFTER-GAME-UPDATE.md).
