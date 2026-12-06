# The active configs

Both files replace `game/citadel/gameinfo.gi`. They preserve the owner's performance-first preferences;
this repository does not establish measured FPS gains or current matchmaking compatibility. Use the
[installer](../README.md) (`-Ex` for experimental) or [manual installation and rollback](INSTALL.md).

The [complete setting reference](SETTING-REFERENCE.md) covers every active assignment, disabled tweak,
engine section and mod path in both files. It distinguishes console registration defaults, stock file
assignments and upstream values, and records uncertainty rather than treating an inherited comment as proof.

## Current provenance (reviewed 2026-12-06)

- **Stable:** OptimizationLock **4.1**, pinned to `main` @
  [`895b7d43ff35ce7dd7f1eeb900fd0fb20988a755`](https://github.com/Sqooky/OptimizationLock/tree/895b7d43ff35ce7dd7f1eeb900fd0fb20988a755)
  (4.1 landed in [`ff494a9`](https://github.com/Sqooky/OptimizationLock/commit/ff494a9732b94ec84a1228ddfe1f475d93cb9aaf);
  `895b7d4` only deletes Clutter be Gone addon files), pulled in on November 30 at the owner's request with every
  owner setting below kept. Before that: 4.0 (`48f2ed1`, November 19), 3.9 (`1dbf679`, November 4), 3.8
  (`69a665c`, November 2), then the soul-orb debug drawing turned off on November 3, and 3.7.1 hotfix (`cbb7041`, October 27).
  On November 20 both took Valve's new stock-tail rate minimum with the build 6864 repin below; upstream 4.1 now
  has it too.
  Stable and experimental are byte-identical (SHA-256 `4bb24324…8c6f862b`).
  **v1.4 is the last freeze (3.6), not the current file.**
- **Experimental:** byte-identical to stable since its October 27 reset to a copy of stable; it has taken every sync
  since (3.8, 3.9, 4.0, 4.1) together with stable, and the HUD block tuned on it
  ([PR #95](https://github.com/ghempy53/deadlock-config/pull/95), [PR #96](https://github.com/ghempy53/deadlock-config/pull/96))
  became stable's. Earlier restarts were October 15 from stable v1.2
  ([PR #60](https://github.com/ghempy53/deadlock-config/pull/60)) and October 17 from stable 3.5.3
  ([PR #63](https://github.com/ghempy53/deadlock-config/pull/63)); intermediate hashes and differences are in the
  [changelog](CHANGES.txt) and git history.
- **Latest check (2026-12-06):** upstream `main` is still `895b7d4` (GitHub now redirects the repository to
  `Sqooky/Sqooky-configs-or-Optimizationlock`; both names resolve to the same commit and the tools still work); `utils/upstream_diff.py` reports its `gameinfo.gi`
  byte-identical to the 4.1 pin, so there is nothing to sync. Valve has shipped builds 6865 to 6897
  ([GameTracking 39b80b6](https://github.com/SteamTracking/GameTracking-Deadlock/tree/39b80b69e0c36139faef4cceb71abf2f9303db44),
  December 4, source revision 11308769) since the pin below. The stock `gameinfo.gi` is unchanged at every one. Dump
  changes since the pin (30 added, 15 changed, 2 absent) touch one name these configs set: from build 6882
  `citadel_hud_objective_health_debug_show_midboss` is flagged `gameinfo_cannot_override`. Both configs write `false`,
  its default, so the flag changes nothing either way. Against build 6897, `convars.py audit` reports 20 errors per
  config (19 at the pin) and `stock_diff` is unchanged. The pin stays build 6864 until a repin is requested. The
  upstream checks of November 21, 24 and 28 ([PR #109](https://github.com/ghempy53/deadlock-config/pull/109),
  [PR #110](https://github.com/ghempy53/deadlock-config/pull/110), [PR #111](https://github.com/ghempy53/deadlock-config/pull/111))
  found the 4.0 `gameinfo.gi` unchanged and were superseded by the 4.1 sync. Upstream's root `cvars_we_cannot_set.txt`
  (added November 23) lists every `gameinfo_cannot_override` or `replicated` name and matched the build 6864 dump name
  for name, so it adds nothing beyond the [blocked-ConVar list](BLOCKED-CONVARS.md).
- **Valve-data baseline (repinned 2026-11-20):** build **6864**, source revision **11254827**, third-party
  [SteamTracking mirror commit 8e7a86aac3fc547d33b02169b352e812702e1d4c](https://github.com/SteamTracking/GameTracking-Deadlock/tree/8e7a86aac3fc547d33b02169b352e812702e1d4c)
  (November 20). Matching `PGIVersion` is observed. Since the previous pin, build 6814
  ([GameTracking e95b323](https://github.com/SteamTracking/GameTracking-Deadlock/tree/e95b323b88d48c3fc4d80066ee603fb75060b248)),
  the stock file changed only at build 6863
  ([GameTracking 10c3b1d](https://github.com/SteamTracking/GameTracking-Deadlock/tree/10c3b1ddab77d16249cc5fbeffffad84315432cc),
  November 18): Valve raised the stock tail's `rate/min` and `sv_minrate` from 98304 to 133120, and both configs took
  133120 with the repin. The dump changed at builds 6826, 6849 and 6857 (16 ConVars added, 9 changed), none of which
  either config sets; the pinned audit is unchanged. Of the pinned supplementary string and preset files only
  `engine2_strings.txt` changed (build dates and parser symbols). OptimizationLock took 133120 in its clean stock copy
  ([`b29993a`](https://github.com/Sqooky/OptimizationLock/commit/b29993a80c01c4bea79273f0a035e93bad4607d1)) and in
  its main config with 4.1.
  Annotation evidence links that cite `e95b323` record the capture they were researched against; every name they
  describe is unchanged at the new pin.
- **Owner test (2026-11-03):** on build 6842 the 3.8 file ran in the hideout and Sandbox and through one full
  matchmade Street Brawl, so matchmaking accepted the 3.8 engine edits for that mode; a regular 6v6 match is untested.
  Owner-reported, one session; details in [research/OWNER-TEST-2026-11-03.md](research/OWNER-TEST-2026-11-03.md).
  Correction the same day: that session was capped at 1000 FPS by the saved value, not uncapped.
- **Owner runtime probe (2026-11-03):** console queries on build 6842 with the current file showed that a value saved
  in `machine_convars.vcfg` overrides this file for `archive` ConVars, that two `gameinfo_cannot_override` lines read
  Valve's defaults, and that plain and `cheat` lines apply in a local session (online untested). Uncapped FPS needs
  the Steam launch options `+fps_max 0 +fps_max_ui 0`. Details in
  [research/OWNER-PROBE-2026-11-03.md](research/OWNER-PROBE-2026-11-03.md).

## Owner decisions retained in the current files

| Setting | Written intent | Evidence / limit |
| --- | --- | --- |
| `fps_max`, `fps_max_ui` | 0 / 0, uncapped | [PR #73](https://github.com/ghempy53/deadlock-config/pull/73); preserve uncapped preference. Both are archived: a saved value wins, and the menu sliders stop at 1000. The owner's profile needed Steam launch options `+fps_max 0 +fps_max_ui 0` (owner-tested 2026-11-03; the game then saves 0) |
| `steam_inputhandler_enabled` | false | Same PR. One occurrence since 4.1 dropped the second on November 30; upstream's remaining line says true and this file keeps false |
| `r_texture_stream_mip_bias` | 1 in both | Owner request October 27 for slightly better textures, one step up from 2 ([PR #72](https://github.com/ghempy53/deadlock-config/pull/72)); preset 1 also requests 1. Upstream pulls keep 1 whatever upstream sets. Untested in game |
| `r_texture_pool_size` | 6400 MB | [PR #73](https://github.com/ghempy53/deadlock-config/pull/73); not a guarantee of physical VRAM residency or a measured gain |
| `r_texturefilteringquality` | 0, bilinear per console help | Retained upstream filtering; the temporary full-resolution/8x experiment was superseded |
| `r_texture_stream_max_resolution` | disabled | No cap requested by this line; not proof another layer cannot impose one |
| `r_particle_min_timestep` | disabled, declared default 0 | Owner-reported bisect in [PR #70](https://github.com/ghempy53/deadlock-config/pull/70), propagated in [PR #71](https://github.com/ghempy53/deadlock-config/pull/71); no measured cost recorded |
| `r_aspectratio` | 2.54 in both | Owner request October 27 after deleting the FOV mod: the 110 FOV equivalent with the in-game slider at 90 (value = 1.778 x tan(FOV/2)). Supersedes [PR #84](https://github.com/ghempy53/deadlock-config/pull/84); upstream pulls keep 2.54 whatever upstream sets. Untested in game |
| Damage-number lifetime override | absent | Owner removed it in [PR #74](https://github.com/ghempy53/deadlock-config/pull/74); saved/menu values still matter |
| `citadel_orb_debug_draw_state` | disabled in both, Valve default -1 | Owner report 2026-11-03: red and green debug circles on soul orbs in the hideout soul-confirm practice, only on local servers (the ConVar is server-side). Most likely visible since 3.8 set `debug_draw_enable` back to true, its default. OptimizationLock 3.9 disabled it too (commented -1; its comment says it gives a debug sphere to the soul orb in the player hideout), and both configs now carry that upstream line. Upstream pulls keep it disabled. Owner-confirmed the same day after installing stable: no circles in the soul-confirm practice |
| HUD readability block (section 3.1, 10 lines) | listed below | Owner request October 27: bigger, higher enemy health numbers and small damage numbers, tuned in experimental ([PR #95](https://github.com/ghempy53/deadlock-config/pull/95), [PR #96](https://github.com/ghempy53/deadlock-config/pull/96)) and copied to stable. Upstream pulls keep the block. First values owner-tested; current values untested in game |

The owner's active renderer is **DX11**, selected by a Steam launch option. Vulkan keys remain inherited;
no Vulkan validation is claimed. `ForceVulkanForMapBuild` is a map-compiler key, not the game renderer selection.
The owner's launch options (2026-11-03): `-dx11 -condebug -high -fullscreen -threads 16 +fps_max 0 +fps_max_ui 0`.
Hardware context: Ryzen 7 9800X3D with SMT on (Task Manager, 2026-11-03: 8 cores, 16 logical processors; earlier
records said off), RTX 5070 12 GB, 1440p/270 Hz. A CPU bottleneck was the owner's working diagnosis, not a
measurement established by this audit.

### HUD readability block

Both files carry the section 3.1 HUD readability block from the October 27 experiments:

| ConVar | Default | Both configs | Purpose |
| --- | --- | --- | --- |
| `citadel_unit_status_max_distance_scale` | 1 | 1.3 | Larger enemy health numbers at range (October 27; first 1.2) |
| `citadel_unit_status_offset_player_z_offset_adjustment` | 16 | 48 | Health bars and numbers higher (first 32) |
| `citadel_damage_text_height_offset_near` / `_far` | 130 / 200 | 134 / 214 | Damage numbers higher; lowered 16 to offset the bar's second rise |
| `citadel_damage_text_new_bullet_offset_x` | 30 | 45 | Damage numbers further right |
| `citadel_damage_text_new_ability_offset_x` | 20 | 35 | Damage numbers further right |
| `citadel_damage_text_new_melee_offset_x` | 20 | 35 | Damage numbers further right |
| `citadel_damage_text_new_pure_offset_x` | 25 | 40 | Damage numbers further right |
| `citadel_damage_text_dynamic_emphasis` | true | false | Damage numbers small: no 150% pop on big hits |
| `citadel_damage_text_follow_healthbar_scale` | true | false | Damage numbers do not grow with the bigger health bar |

## Actual variant differences

None: both files are byte-identical since both took OptimizationLock 4.1 on November 30. New experiments start
from here and get a dated [changelog](CHANGES.txt) entry.

What the 4.1 sync changed in both files (“default” is Valve's registered value; evidence in the changelog):

| Setting | 4.0 (before) | 4.1 (both now) | Note |
| --- | --- | --- | --- |
| Upstream's IK block (8 `ik_*` lines) and animgraph block (7 `animgraph_footlock_*` lines and `animgraph_slowdownonslopes_enabled`) | false | (removed, default true) | IK and foot-lock run again; other `ik_*` lines elsewhere stay |
| `citadel_shoot_forward_offset` | 0 | (removed, default 35) | Shoot position offset forward of the hero and camera plane |
| `citadel_camera_see_distance_max` | 7000 | (removed, default 20000) | Max distance the camera can see an entity |
| `rpg_camera_yaw` | 0 | (removed, default 90) | Cheat |
| `snd_occlusion_bounces`, `snd_occlusion_rays` | 0 / 0 | (removed, default 1 / 4) | Sound occlusion runs again |
| `snd_use_baked_occlusion` | 1 | (removed, default 0) | |
| `phys_cull_internal_mesh_contacts` | true | (removed, default false) | |
| `skeleton_instance_lod_optimization` | true | (removed; disabled false line stays, default false) | |
| `citadel_fibonnaci_sphere_trace_los_max` | 80 | (removed, default 160) | |
| `sv_waterdist` | 0 | (removed, default 12) | |
| `cl_modifier_parallel_gather_status_effect_updates` | false | (removed, default false) | No change |
| `steam_inputhandler_enabled` | false, false | false | Second occurrence removed; owner's false kept |
| `SceneSystem/ShadowmapMaxFilterRadius` | 0, then 8 | 0 | Engine-section duplicate; which line the engine read is unverified |

Every removed ConVar except `steam_inputhandler_enabled` is registered `replicated`, so on Valve's match servers the
server's values most likely applied already (unverified); the removals return Valve's defaults chiefly on servers
the owner's PC runs (hideout, Sandbox, bot games). Upstream gives no reason for them. Also from upstream: version text
4.1, a reworded `citadel_use_pvs_for_players` comment and the stock-tail rate minimum this file already had.

The earlier syncs, 4.0 (November 19), 3.9 (November 4) and 3.8 (November 2), are recorded line by line in the
[changelog](CHANGES.txt). Their lasting engine-section edits are covered under [structural caveats](#structural-caveats).

## Structural caveats

Both configs inherit edits in **RenderSystem, WorldRenderer, SceneSystem and Particles** compared with stock;
since the 3.8 sync both also differ in **Engine2** (`DefensiveConCommands 0`), five of seven.
Historical guard strings name these among seven sections, but that is not a current enforcement test.
The 3.8 sync's `Engine2/DefensiveConCommands 0` (stock 1; no upstream rationale; consumer unresolved) and
`RenderSystem/MinDXLevel 80` (new; consumer unresolved) are the first lines to revert if a config fails to connect.
One matchmade Street Brawl on build 6842 accepted them (owner-reported 2026-11-03); a regular 6v6 match is untested.
Switching from stable to experimental does not restore stock engine sections. If matching fails, use
Steam verification to restore stock and follow [troubleshooting](TROUBLESHOOTING.md).

Each config contains six repeated direct ConVar names, including a repeated stock audio-pathing assignment.
Some pairs conflict, for example `sc_layer_batch_threshold_fullsort` (120 and 20) and `snd_ui_positional`
(false and 1). References retain every occurrence; engine precedence is unverified. Repeated filesystem and
render-mode keys are ordered lists and must not be collapsed.

Original inline comments are preserved as provenance and include speculative or stale claims. The current
reference supersedes unsupported assertions such as guaranteed CPU savings, guaranteed last-wins behavior,
blanket cheat/development startup acceptance, or dump absence proving removal. Questionable entries remain
because this audit is documentation work, not an optimization pass.

### Stable versions

Each version is a frozen copy in `stable-config/v<version>/gameinfo.gi`. It is never edited, so it stays a fixed
reference. `stable-config/gameinfo.gi` is the current stable config and may change; a release that feels right gets
frozen as the next version.

| Version | File | Notes |
| --- | --- | --- |
| **v1.0** (2026-10-13) | [`stable-config/v1.0/gameinfo.gi`](../stable-config/v1.0/gameinfo.gi) | Eskay's config at `f6fdab7` with `r_aspectratio` commented out (SHA-256 `dfad6b32…97b4a8`). The owner's baseline: performance felt excellent. Mods only in `citadel/addons`. |
| **v1.1** (2026-10-15) | [`stable-config/v1.1/gameinfo.gi`](../stable-config/v1.1/gameinfo.gi) | Sqooky's OptimizationLock 3.5.2 at `66db906` with `r_aspectratio 2.12` and `ForceVulkanForMapBuild`, credits and donor comments removed. Tested in game by the owner. SHA-256 `82655cf1…d62a5d64`. |
| **v1.2** (2026-10-15) | [`stable-config/v1.2/gameinfo.gi`](../stable-config/v1.2/gameinfo.gi) | v1.1 with `r_aspectratio 2.11` and `citadel_unit_status_healthbar_highlight_speed 100`. The owner's tested file, verbatim. SHA-256 `37991b5b…840b8e4b`. |
| **v1.3** (2026-10-17) | [`stable-config/v1.3/gameinfo.gi`](../stable-config/v1.3/gameinfo.gi) | Sqooky's OptimizationLock 3.5.3 with `r_aspectratio 2.11`, uncapped FPS, `r_particle_min_timestep` at default (jagged-fire fix), mip bias 2, a 6400 MB texture pool and no texture resolution cap; the two owner lifetime/emphasis overrides removed. Locked at the owner's request. SHA-256 `b5fbeb3e…33ab3dc2`. |
| **v1.4** (2026-10-20) | [`stable-config/v1.4/gameinfo.gi`](../stable-config/v1.4/gameinfo.gi) | Sqooky's OptimizationLock 3.6 at `aba20cd` (upstream unchanged through `690e4fb`) with `r_aspectratio` commented out (owner's FOV mod), uncapped FPS, `r_particle_min_timestep` at default, mip bias 2, a 6400 MB texture pool and no texture resolution cap. Locked at the owner's request. Byte-identical to the then-current stable file on 2026-10-20; not the current stable file (SHA-256 `3fb7a0c6…7b790141`). |

`DeadlockConfig-Update` installs only the current stable and experimental configs. To use a frozen version, copy its
file [by hand](INSTALL.md).

A game update can change how a frozen version behaves (renamed or blocked convars, a new matchmaking check) without
the file changing.

## Comparing and testing

```sh
python3 utils/compare.py stable-config/gameinfo.gi experimental-config/gameinfo.gi
python3 utils/check.py --config both
python3 utils/reference.py --check
```

`compare.py` without file arguments retains the historical v1.0-versus-experimental comparison.
Static comparisons show written assignments, not values after startup, menu changes or server replication.

For an authorized test, record the game build, renderer, mods, saved video settings, config hashes, frame-time
capture and scenario. Restart between files; alternate runs and repeat the same route. A bot/Sandbox result
cannot establish online fight performance because server-only settings and workload differ. Preserve the owner's
uncapped and rendering preferences. See [open checks](research/AUDIT-2026-10-22.md) and the
[refresh procedure](AFTER-GAME-UPDATE.md).
