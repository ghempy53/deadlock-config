# Deadlock config audit · December 20, 2026 UTC

**Both files are byte-identical to their respective versions at [PR #118](https://github.com/ghempy53/deadlock-config/pull/118).**
Their comments differ. Active and disabled settings, order and line numbers match. See
[hashes and owner decisions](CONFIGS.md#variant-differences). No tuning, deletion or upstream adoption.

## Evidence and coverage

The [GameTracking capture](https://github.com/SteamTracking/GameTracking-Deadlock/tree/f01138fa6ce761352d3e3cc76661d6b9731602ad)
was still the public head on December 20 UTC. Its [steam.inf](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/steam.inf)
reports client and server **6913**, source **11337474**, dated December 11 at 20:14:24, captured December 12
at 04:30 UTC. The last distinct pin was [6899](https://github.com/SteamTracking/GameTracking-Deadlock/tree/741383d8ab9953c63d42ebff59b51ea180805e1f)
(source 11312395, December 7 capture). Steam’s [version endpoint](https://api.steampowered.com/ISteamApps/UpToDateCheck/v1/?appid=1422450&version=6913) returned no app information and no
installed client was available here. A newer unmirrored build cannot be excluded.

The [manifest](reference/sources.json) pins revisions, timestamps and SHA-256 hashes. [PR #118](https://github.com/ghempy53/deadlock-config/commit/9043c1d35f8fc85792b671eb8098c34b85453c35) started its comparison
with the last capture before November 19 UTC, then covered every build capture through December 19 at
23:34 UTC. Across 25 snapshots (24 build numbers, including two captures of 6864), that audit compared
`steam.inf`, stock `gameinfo.gi`, both console dumps and the reconstructed settings layout. Unchanged
file hashes carry forward in `changed_sha256`. The README-only commit is excluded. SteamTracking is a
third-party mirror. Its strings, reconstructed resources and registration metadata cannot establish native
execution. [Official Steam feed](https://store.steampowered.com/feeds/news/app/1422450/?l=english) ·
[Valve forum changelog](https://forums.playdeadlock.com/forums/changelog.10/)

| [Assessment](SETTING-REFERENCE.md#classification) | Unique active direct names | All unique active paths |
| --- | ---: | ---: |
| Confirmed effective on 6913 through this file | 0 | 0 |
| Conditionally effective | 76 | 360 |
| Blocked through gameinfo by declaration | 16 | 16 |
| Confirmed obsolete | 0 | 0 |
| Unresolved | 321 | 367 |
| **Total per file** | **413** | **743** |

Of the 76 conditional names, 72 have a stock assignment and four have matching nondefault
[6842 Hideout readbacks](research/OWNER-PROBE-2026-11-03.md). That supports a possible route only.
The 321 unresolved names comprise 38 missing registrations, four outside bounds, two conflicting pairs
(counted once per name) and 277 other registrations lacking this level of evidence.
A same-default request can still matter. Disabled examples make no request.

Each 1,328-line file has **855 documented paths**, 56 sections, 760 active scalars, one empty section
and 125 disabled examples. There are 419 direct assignments plus 116 disabled direct examples.
After the end banner at line 1166, `rate` starts the tail at 1169. It contains 79 direct assignments,
eight nested fields for `rate`, `voice_always_sample_mic` and `speaker_config`, then four Memory fields.
All 87 tail fields appear in stock order. Only `fps_max` and `fps_max_ui` differ from stock (0/0
versus 400/120). The two memory estimates of 1 match stock. They do not establish an allocation limit.
[Every occurrence](reference/coverage.json) · [Per-setting evidence, scope, bounds and tests](SETTING-REFERENCE.md)

An independent pass rechecked both GitHub heads, 26 current files and 62 historical comparison
hashes, plus 29 older source hashes in `comparison.historical_sources`. A separate line scanner and dump reader
reconciled path, value, source line, state and order with the generated inventory. They found **886 entries**
per file, 378 in stock and 877 upstream. Of 116 disabled ConVar examples, 106 matched registrations,
three matched commands and seven matched neither. Eight names also occur active. The separate dumps contain 4,919
ConVars and 1,437 commands. The project subset has 18 literal layout bindings
across 17 names and nine names in presets. A binding does not prove a saved or applied value.

The Steam feed still led with December 10. Dates below follow announcement titles, so the November
27 and 29 notes appeared the next day in UTC. The public forum changelog and developer posts reviewed
did not supply a newer configuration rule. The [6913 matchmaking message](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/resource/localization/citadel_main/citadel_main_english.txt#L1689)
names Tools mode and seven sections. Its presence alone cannot prove a rejection.

## Updates in the review window

- [November 26](https://store.steampowered.com/news/app/1422450/view/680768104678032838) added HUD
  information around the minimap, Rift and Rejuvenator, plus Sandbox bot drills. The
  [November 27 balance follow-up](https://store.steampowered.com/news/app/1422450/view/680768104678033231)
  supplied no new configuration instructions. [6882](https://github.com/SteamTracking/GameTracking-Deadlock/commit/09f9017193cc65084ef86aff45b7b3458fb2db0c)
  added the override restriction on `citadel_hud_objective_health_debug_show_midboss`. Both files write its default.
- [November 29](https://store.steampowered.com/news/app/1422450/view/680768104678033485) changed Mid-Boss
  HUD and drop timing with synchronized audio. [November 30](https://store.steampowered.com/news/app/1422450/view/680768104678034212)
  reverted variable drop timing to a fixed 6.5 seconds. These are gameplay cues to check, with no evidence
  of changed audio ConVar precedence. Build 6897 added a shop build-browser binding in the settings layout.
- [December 10](https://store.steampowered.com/news/app/1422450/view/708916870625886389) announced snow,
  winter activities and gifts. [6905](https://github.com/SteamTracking/GameTracking-Deadlock/commit/37c2518b18fb51058f81f08dbe153e1a8cfa2e63)
  added stock `phys_cull_internal_mesh_contacts 1`, already present here. The PGI token stayed unchanged.
  The dump added flagged `r_citadel_snow` and `lb_envmap_baked_texture_array`, neither configured.
  The menu replaced Area Lights with Shader detail. Presets now request shader levels 0, 1, 2, 2.
  This mapping comes from the capture. The holiday announcement makes no tuning claim.
- Net dump changes since 6864 were **51 added, 15 absent, 17 changed**. Since 6899 the counts were
  **17, 13, 3**. Only the Mid-Boss flag, shader addition and four missing names below touched configured
  names across the window. No further stock, console dump or settings layout change in 6909, 6911,
  6912 or 6913. None of the five Steam posts establishes new override or matchmaking rules.
- [OptimizationLock 4.1](https://github.com/Sqooky/OptimizationLock/commit/ff494a9732b94ec84a1228ddfe1f475d93cb9aaf)
  dropped several IK, foot-lock, camera and sound overrides and changed the rate floor.
  [4.2](https://github.com/Sqooky/OptimizationLock/commit/5b2cb63cd13b9ecc04298912ac7dca83b17314ef)
  added the shader and stock physics requests. Later edits respelled trooper glow and changed the aspect
  request to 2.30. [December 14 head](https://github.com/Sqooky/OptimizationLock/tree/235825230e0d1a2402fc4ce26ca2de7af5a38c0e)
  still matches the upstream pin. The comparison covers the starting file and 11 intervening commits.
  The owner keeps 2.54. No synchronization performed.
  [PR 112](https://github.com/ghempy53/deadlock-config/pull/112) · [PR 115](https://github.com/ghempy53/deadlock-config/pull/115) · [PR 117](https://github.com/ghempy53/deadlock-config/pull/117)

## Why the questionable entries remain

No observation isolates
current enforcement of any blocked line. Missing names, repeated values, flags and range problems
supply no conclusive retirement evidence. Use the following checks only in a separate diagnostic copy.
Keep the owner’s renderer, launch options, saved data and mods recorded and fixed for each comparison.

| Finding | Evidence and smallest useful check |
| --- | --- |
| [16 active, nine disabled, 127 total restricted names](BLOCKED-CONVARS.md) | Twelve active requests differ from registration defaults. Two read their defaults in 6842. Compare readable values in stock and custom startup logs and Hideout with identical saved settings. Look for explicit rejection. Matching a default alone cannot establish enforcement. |
| Four requests outside declared bounds | Dynamic shadow base 16 vs 128–2048, subsurface samples 0 vs 3–15, character decals 4 vs minimum 256, preset 9 vs 0–3. Check initialization diagnostics and live values before opening Video and after applying it. Clamping, rejection and replacement remain open. Disabled retry delay 15, hero FOV 106 and texture cap 128 also fall outside bounds. |
| Four lost dump matches at 6905 | `r_arealights`, `citadel_hideout_ball_show_juggle_count`, `citadel_hideout_ball_show_juggle_fx` and `citadel_show_minimap_reveal_indicators`. The [client still contains setting.r_arealights](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/bin/win64/client_strings.txt#L44567). Check a fixed lit scene with identical Shader detail. Check Hideout ball count and effects separately from the new juggle minigame, and minimap indicators during a reveal. No alias confirmed. |
| Other 34 missing active names | Four survive in stock at config lines 1188, 1197, 1232 and 1292. For any missing name check console help or registration diagnostics in the appropriate module, then compare one isolated request on restart. Silence is inconclusive. |
| Six repeats | Full-sort threshold 120 then 20 and positional UI sound false then 1 conflict. Compare single-value controls with the original pair. Particle aggregation, collection batching, parallel interpolation and Steam Audio pathing repeat equivalent values. Preserve all six. |
| Saved, menu and server layers | [Machine defaults](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/cfg/machine_convars_default.vcfg#L6) direct engine/system defaults and bounds to gameinfo and distinguish compiled mod defaults. [Engine diagnostics](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/bin/win64/engine2_strings.txt#L3292) mention resets on remote connection. Repeat the [11-name probe](AFTER-GAME-UPDATE.md#runtime-checks) before menu changes, locally, online and after restart. Check which default actually applies. |
| Engine and mod paths | Five historically guarded sections differ. MaterialSystem2 and NetworkSystem match. FileSystem adds mounts and ResourceCompiler changes a shadow resolution. Check startup and mount logs, then a normal 6v6 connection against stock with mods isolated. Test build-only keys in the corresponding tool. A successful Street Brawl in 6842 cannot certify 6913. |

## Proposed comment corrections

PR #118 corrected **49 stable tag mismatches** in experimental (43 active and six disabled).
Of those, 25 asserted a different value and 24 were empty placeholders. Another 30 stable tags lack
a matching registration, including 26 nonblank claims and four placeholders. Experimental removed those
tags. Empty placeholders indicate missing documentation.
Examples include shader quality 2, mip bias 0, ragdoll limit 20, update rate 20 versus stock 128, and
stock fog tile size for tools 128. Three disabled names are [commands](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/commands.txt)
(`cl_interp`, `ai_disable`, `enable_priority_boost`). The reference now links UI controls, preset values,
the older owner observations and configuration limits. [Camera, HUD and saved-value corrections](IN-GAME-SETTINGS.md)
separate the 110° target, emphasis request and shader appearance from measured behavior.

Leave both files intact. For a future authorized comment pass, start with the experimental wording
for these tags. Use the pinned audit to list every mismatch. Further examples follow.

| Lines | Suggested wording or correction |
| --- | --- |
| Stable 148–162 | Distinguish stock assignments from engine defaults. A binary string does not establish an absent default. |
| Stable 609–619 | No input latency measurement. Physics is requested on. Dynamic lights are flagged against gameinfo. Shop blur and particle fetch lack registrations. Steam Input off has no demonstrated FPS gain. |
| Stable 638, 648, 670 | 2.54 targets 110° under an unverified projection. Mid-Boss debug false is restricted. Emphasis off requests a change without establishing a particular font size. |
| Stable 706–707, 784, 823–829, 852, 915–922 | Mip bias defaults to 0. Describe filtering, clutter, particle, Vulkan and audio requests without promising savings or imperceptible delay. |
| Experimental 767, 922, 1264 | Say that live values **matched** saved data in the 6842 Hideout probe. The test did not isolate every layer. The mix-ahead request was then 0.05. |

## What the previous audit missed

- The stable report treated 34 custom and four stock-matching assignments with no registration as
  nondefault. Independently comparing every line gives **259 different without a stock match + 60 different
  matching stock + 62 equal + 38 unknown = 419**. All three visible groups in the regenerated
  [report](STABLE-NONDEFAULT-CONVARS.md) agree in order and value.
- A changelog mention made the upstream tool start at the comparison head rather than the
  [adopted baseline](CONFIGS.md#current-status-checked-2026-12-30-utc). The old grouped comparison
  could hide reordered keys, disabled examples and empty sections. Its upstream summary omitted a
  commented placeholder. The only upstream value change since adoption was the declined aspect edit.
- Six full-dump records include named enums. The parser counted their type names as flags.
  None occurs in these configs. Full-dump lookup and comparisons now distinguish both fields.
- The 110° equivalence, equal-default no-op claims and assertions of runtime precedence were too strong.
  [Owner readbacks](research/OWNER-PROBE-2026-11-03.md) describe one profile. That probe cannot establish the earlier session’s cap. [PR #91](https://github.com/ghempy53/deadlock-config/pull/91)
  set bias 1 after #72 had set experimental to 2.

## Validation

[Known findings](../utils/known-findings.txt) names every accepted diagnostic behind these counts.
[Run the checks](../utils/README.md) to compare. The same config findings were present before and after this pass.

| Check | Result |
| --- | --- |
| Syntax, combined | 0 errors, 282 warnings |
| Strict duplicates, combined | 10 errors, 272 warnings. Both files repeat `cl_aggregate_particles`, `r_particle_batch_collections`, `sc_layer_batch_threshold_fullsort`, `cl_interp_parallel` and `snd_ui_positional`. The exact stock audio pathing pair is exempt. |
| Pinned ConVars | 20 errors per file, the [16 restricted names](BLOCKED-CONVARS.md#config-occurrences) and `lb_dynamic_shadow_resolution_base`, `lb_ssss_samples`, `r_character_decal_resolution`, `citadel_video_preset`. Stable 139 warnings, experimental 83. |
| Stock, per file | 5 errors in `RenderSystem`, `Engine2`, `WorldRenderer`, `SceneSystem`, `Particles`. Four warnings for `FileSystem`, `ResourceCompiler` and the two conflicting ConVars above. |
| Ordered comparison and offline generation | No variant differences in declarations. Verified outputs against the pinned raw inputs. |

The bootstrap and installer were exercised with mocked downloads and Steam discovery in PowerShell 7.7.1 on macOS.
No Windows install, game launch, matchmaking session or benchmark was performed.
