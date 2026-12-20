# In-game settings and saved values

Current owner intent: **DX11, uncapped FPS, Reflex On**, 1440p/270 Hz; retain existing scaling preferences.
These are owner choices, not newly tested recommendations. [CONFIGS.md](CONFIGS.md) records the active files.

## Saved values and frame limits

In the [owner probe](research/OWNER-PROBE-2026-11-03.md) on build 6842, five archived values matched
`Steam\userdata\<id>\1422450\local\cfg\machine_convars.vcfg`. The two FPS limits read 1000 until the owner
added `+fps_max 0 +fps_max_ui 0`. They then read 0 and the game saved 0. Keep both options. The other three
were `cam_ideallag`, `cl_ragdoll_limit` and `snd_mixahead` (then requested 0.05, now 0.01).
There are 21 active direct archived names, 18 requested away from registered defaults. The probe does
not settle other names, profiles without saved values, online behavior or current precedence.

The [6913 layout](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/pak01_dir/panorama/layout/popups/popup_settings.xml#L1011)
defines 60–1000 sliders at lines 1011 and 1048. The [tooltips](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/resource/localization/citadel_main/citadel_main_english.txt#L3917)
document extended launch values and disabled out-of-range sliders. Neither slider can select zero.

Query one variable per line with `exec probe` as in [the refresh procedure](AFTER-GAME-UPDATE.md#runtime-checks).
Some restricted names may be unreadable. A silent query does not establish the effective value.

## Video and textures

Both configs request mip bias **1** (October 27, one step up from 2), texture pool **6400 MB**, bilinear
filtering **0**, and leave the maximum texture-resolution override disabled. The pinned Valve preset files
(`video_defaults_0` to `_3` in the [source manifest](reference/sources.json)) request mip biases **2, 1, 0, 0** for
preset indices **0–3**. The separate texture control binds Low, Med and High to **2, 1, 0**.
Med matches the owner’s bias 1 request. The saved menu value was not inspected. Startup precedence is untested.

The captured layout changed in build 6905. It replaced the Area Lights toggle with Shader detail. Both configs request
`r_citadel_shader_quality 0` (Low). The menu binds Low, Med and High to 0, 1 and 2. Presets request
0, 1, 2 and 2. On December 12 the owner found Low looked fine and saw the rendered result change
with the menu on build 6913. Keep Low to match the file. The observation establishes a visual response.
It did not isolate a ConVar readback, saved startup value or frame time.

The [full reference](SETTING-REFERENCE.md) links each overlapping control. The menu also offers preset
levels 0–3 (the file requests 9), SSAO 0 for Off, shadow and fog 0 for Low, separate post and effects bloom
switches and `r_depth_of_field`. The latter differs from flagged `r_citadel_depthoffield_enable`.
The speaker menu offers headphones (0) and two speakers (2). Its stock bounds alone do not explain 1.

Do not set a menu FPS limit to 1,000 as a substitute for the uncapped rule. A `gameinfo.gi` request is not proof
that the saved `video.txt` or a later menu action cannot replace it.

Use the [installation guide](INSTALL.md) to locate saved video settings. Record values before startup, after
startup, after changing the menu and after restart. Do not delete saved settings to make the documentation
appear correct. Record the actual build and menu labels when verifying a menu-to-ConVar mapping.

## Camera, HUD and input

- The owner removed the FOV mod on October 27 and chose **`r_aspectratio 2.54`** for a target of 110°.
  The [hero slider](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/pak01_dir/panorama/layout/popups/popup_settings.xml#L1296) spans 75–90°, consistent with the owner’s Sandbox cap report. At 90°, assuming
  fixed vertical coverage and a 16:9 horizontal reference, `2 × atan(2.54 / (16/9))` gives about 110°.
  A 4:3 base would give about 125°. Spectator controls are separate. Neither projection convention is established by help or the menu.
  To distinguish them locally, use a distant centered landmark with a level camera, note yaw with `getpos`,
  then use `setang` to turn 55° without moving. If the camera shifts or the commands are restricted, stop. Expect the landmark near the edge for 110° or about 7°
  inside for 125°. These commands carry cheat flags. Use only in an appropriate local test session.
- Both configs request vertical model-camera flattening **true** and horizontal flattening **false**. Valve's help
  describes motion-sickness/camera-axis handling, not lower input latency.
- Both retain inherited wobble/height/pitch/lag changes.
- PR #74 removed the lifetime and emphasis overrides. [PR #96](https://github.com/ghempy53/deadlock-config/pull/96)
  restored `citadel_damage_text_dynamic_emphasis false` alongside `citadel_damage_text_follow_healthbar_scale false`.
  The lifetime override remains absent. The inherited `citadel_damage_text_batching_window_ability 1000`
  lacks a matching dump entry. Its units and effect are unresolved.
- The Interface menu uses separate fields for health numbers, critical effects, hero name mode and cumulative
  damage. Name mode 2 means None. Its interaction with `citadel_unit_status_hide_names` is unverified.
- Both configs omit a health-bar width override and request highlight speed **999**; this is not proof of
  mathematically zero interpolation.
- Owner's Interface menu (reported 2026-10-27): health numbers on, ally health numbers off, critical health effects
  on, name above health bars none, cumulative damage off. Both configs request larger, higher enemy health numbers and
  small, higher, further-right damage numbers ([CONFIGS.md](CONFIGS.md#hud-readability-block)). Owner-reported
  after the first values: damage-number position right, health numbers a tad small; the second values are untested.
- Steam Input is requested off. Camera-shake reduction was an owner menu preference; current menu state was not
  inspected.

The [interface reference](reference/generated/interface.md) lists test status and available defaults and flags.
