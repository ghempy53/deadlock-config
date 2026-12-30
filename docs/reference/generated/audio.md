# Audio and voice

[Reference index and evidence rules](../../SETTING-REFERENCE.md). Generated; edit the JSON annotations, not this file.

58 unique setting paths. Valve and OptimizationLock data come from the [pinned sources](sources.md).

## Contents

- [`ConVars/audio_enable_spawn_mask_mix_layer`](#setting-convars-audio_enable_spawn_mask_mix_layer)
- [`ConVars/audio_enable_vmix_mastering`](#setting-convars-audio_enable_vmix_mastering)
- [`ConVars/audio_enclosure_calc_enabled`](#setting-convars-audio_enclosure_calc_enabled)
- [`ConVars/audio_viewing_damage_decay_time`](#setting-convars-audio_viewing_damage_decay_time)
- [`ConVars/audio_viewing_damage_hold_time`](#setting-convars-audio_viewing_damage_hold_time)
- [`ConVars/cl_disconnect_soundevent`](#setting-convars-cl_disconnect_soundevent)
- [`ConVars/disable_source_soundscape_trace`](#setting-convars-disable_source_soundscape_trace)
- [`ConVars/dsp_volume`](#setting-convars-dsp_volume)
- [`ConVars/reset_voice_on_input_stallout`](#setting-convars-reset_voice_on_input_stallout)
- [`ConVars/snd_boxverb_simd`](#setting-convars-snd_boxverb_simd)
- [`ConVars/snd_diffusor_simd`](#setting-convars-snd_diffusor_simd)
- [`ConVars/snd_enable_subgraph_corenull_passthrough`](#setting-convars-snd_enable_subgraph_corenull_passthrough)
- [`ConVars/snd_envelope_rate`](#setting-convars-snd_envelope_rate)
- [`ConVars/snd_event_browser_default_stack`](#setting-convars-snd_event_browser_default_stack)
- [`ConVars/snd_event_browser_focus_events`](#setting-convars-snd_event_browser_focus_events)
- [`ConVars/snd_mixahead`](#setting-convars-snd_mixahead)
- [`ConVars/snd_report_audio_nan`](#setting-convars-snd_report_audio_nan)
- [`ConVars/snd_sos_max_event_base_depth`](#setting-convars-snd_sos_max_event_base_depth)
- [`ConVars/snd_soundmixer`](#setting-convars-snd_soundmixer)
- [`ConVars/snd_soundmixer_update_maximum_frame_rate`](#setting-convars-snd_soundmixer_update_maximum_frame_rate)
- [`ConVars/snd_soundmixer_version`](#setting-convars-snd_soundmixer_version)
- [`ConVars/snd_steamaudio_active_hrtf`](#setting-convars-snd_steamaudio_active_hrtf)
- [`ConVars/snd_steamaudio_baked_dimensions_probelookup_usealternate`](#setting-convars-snd_steamaudio_baked_dimensions_probelookup_usealternate)
- [`ConVars/snd_steamaudio_custombake_dimensions_outsidefield_bake_enabled`](#setting-convars-snd_steamaudio_custombake_dimensions_outsidefield_bake_enabled)
- [`ConVars/snd_steamaudio_custombake_dimensions_size_and_inout_bake_enabled`](#setting-convars-snd_steamaudio_custombake_dimensions_size_and_inout_bake_enabled)
- [`ConVars/snd_steamaudio_custombake_dimensions_smallsizefield_bake_enabled`](#setting-convars-snd_steamaudio_custombake_dimensions_smallsizefield_bake_enabled)
- [`ConVars/snd_steamaudio_dimensions_grid_height_max`](#setting-convars-snd_steamaudio_dimensions_grid_height_max)
- [`ConVars/snd_steamaudio_dimensions_max_ray_length`](#setting-convars-snd_steamaudio_dimensions_max_ray_length)
- [`ConVars/snd_steamaudio_enable_custom_hrtf`](#setting-convars-snd_steamaudio_enable_custom_hrtf)
- [`ConVars/snd_steamaudio_enable_pathing`](#setting-convars-snd_steamaudio_enable_pathing)
- [`ConVars/snd_steamaudio_enable_reverb`](#setting-convars-snd_steamaudio_enable_reverb)
- [`ConVars/snd_steamaudio_invalid_path_length`](#setting-convars-snd_steamaudio_invalid_path_length)
- [`ConVars/snd_steamaudio_ir_duration`](#setting-convars-snd_steamaudio_ir_duration)
- [`ConVars/snd_steamaudio_load_dimensions_data`](#setting-convars-snd_steamaudio_load_dimensions_data)
- [`ConVars/snd_steamaudio_load_materials_data`](#setting-convars-snd_steamaudio_load_materials_data)
- [`ConVars/snd_steamaudio_load_occlusion_data`](#setting-convars-snd_steamaudio_load_occlusion_data)
- [`ConVars/snd_steamaudio_load_pathing_data`](#setting-convars-snd_steamaudio_load_pathing_data)
- [`ConVars/snd_steamaudio_load_reverb_data`](#setting-convars-snd_steamaudio_load_reverb_data)
- [`ConVars/snd_steamaudio_max_occlusion_samples`](#setting-convars-snd_steamaudio_max_occlusion_samples)
- [`ConVars/snd_steamaudio_max_probes_customdata_dimensions`](#setting-convars-snd_steamaudio_max_probes_customdata_dimensions)
- [`ConVars/snd_steamaudio_num_diffuse_samples`](#setting-convars-snd_steamaudio_num_diffuse_samples)
- [`ConVars/snd_steamaudio_num_threads`](#setting-convars-snd_steamaudio_num_threads)
- [`ConVars/snd_steamaudio_pathing_order`](#setting-convars-snd_steamaudio_pathing_order)
- [`ConVars/snd_steamaudio_pathing_order_rendering`](#setting-convars-snd_steamaudio_pathing_order_rendering)
- [`ConVars/snd_steamaudio_reverb_level_db`](#setting-convars-snd_steamaudio_reverb_level_db)
- [`ConVars/snd_steamaudio_reverb_order_rendering`](#setting-convars-snd_steamaudio_reverb_order_rendering)
- [`ConVars/snd_steamaudio_reverb_update_rate`](#setting-convars-snd_steamaudio_reverb_update_rate)
- [`ConVars/snd_ui_positional`](#setting-convars-snd_ui_positional)
- [`ConVars/snd_ui_spatialization_spread`](#setting-convars-snd_ui_spatialization_spread)
- [`ConVars/sos_use_guid_filter`](#setting-convars-sos_use_guid_filter)
- [`ConVars/speaker_config/default`](#setting-convars-speaker_config-default)
- [`ConVars/speaker_config/max`](#setting-convars-speaker_config-max)
- [`ConVars/speaker_config/min`](#setting-convars-speaker_config-min)
- [`ConVars/update_voices_low_priority`](#setting-convars-update_voices_low_priority)
- [`ConVars/voice_always_sample_mic/default`](#setting-convars-voice_always_sample_mic-default)
- [`ConVars/voice_always_sample_mic/version`](#setting-convars-voice_always_sample_mic-version)
- [`ConVars/voice_in_process`](#setting-convars-voice_in_process)
- [`ConVars/voice_input_stallout`](#setting-convars-voice_input_stallout)

<a id="setting-convars-audio_enable_spawn_mask_mix_layer"></a>
## `ConVars/audio_enable_spawn_mask_mix_layer`

Enables the mix layer that mutes selected sounds at map-load boundaries.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L915](../../../stable-config/gameinfo.gi#L915)) |
| Experimental | `false` (active, [L915](../../../experimental-config/gameinfo.gi#L915)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`.

**Console help:** Enables the mix layer which mutes certain sounds at map load boundaries.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested false may expose sounds otherwise muted while loading. Calling this a general in-match audio optimization overstates the declared purpose.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-audio_enable_vmix_mastering"></a>
## `ConVars/audio_enable_vmix_mastering`

Enables vmix mastering digital signal processing.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L916](../../../stable-config/gameinfo.gi#L916)) |
| Experimental | `false` (active, [L916](../../../experimental-config/gameinfo.gi#L916)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat clientdll`.

**Console help:** Enables mastering DSP in vmix.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested false can change output processing if honored. A CPU saving, unchanged loudness, and preserved directional cues are unverified.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-audio_enclosure_calc_enabled"></a>
## `ConVars/audio_enclosure_calc_enabled`

Enables calculations classifying entities as indoors or outdoors.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1253](../../../stable-config/gameinfo.gi#L1253)) |
| Experimental | `0` (active, [L1253](../../../experimental-config/gameinfo.gi#L1253)) |
| Stock gameinfo override | `0` (active) |
| OptimizationLock pinned upstream | `0` (active) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `clientdll developmentonly gamedll replicated`.

**Console help:** Enables/disabled calculations that determine entity interior vs exterior.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains stock 0; this does not prove every audio enclosure effect is disabled. Replicated actual state and sound-path use are unverified.

**Applicability and effectiveness:** No renderer-specific applicability found. Replicated: server authority may replace a local request online; startup assignment does not prove online value. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-audio_viewing_damage_decay_time"></a>
## `ConVars/audio_viewing_damage_decay_time`

Duration for viewing damage to decay to zero, according to the dump. The help gives no unit.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L917](../../../stable-config/gameinfo.gi#L917)) |
| Experimental | `0` (active, [L917](../../../experimental-config/gameinfo.gi#L917)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active) |

**Valve registration:** default `3`; bounds `not declared … not declared`; flags `clientdll developmentonly`.

**Console help:** Duration for viewing damage to decays to 0.0.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Added by OptimizationLock 3.7; stable takes it with the 3.7.1 sync at the owner's request. Original individual rationale is not documented.

**Benefits and trade-offs:** The request of 0 might shorten decay. Special handling of zero, the exact cue and any CPU saving remain unverified.

**Applicability and effectiveness:** Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump and upstream review only (2026-10-27 sync). No in-game test or measured FPS/latency result.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/cbb70417d7585d65097e96984e05bac52e2fae06/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/Sqooky/OptimizationLock/commit/9a44475aad3cd32e51938341253bd1375dfe29c6).

<a id="setting-convars-audio_viewing_damage_hold_time"></a>
## `ConVars/audio_viewing_damage_hold_time`

Valve help: duration before viewing damage begins to decay. Default 3, requested 0.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L918](../../../stable-config/gameinfo.gi#L918)) |
| Experimental | `0` (active, [L918](../../../experimental-config/gameinfo.gi#L918)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active) |

**Valve registration:** default `3`; bounds `not declared … not declared`; flags `clientdll developmentonly`.

**Console help:** Duration before viewing damage begins to decay.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Added by OptimizationLock 3.7; stable takes it with the 3.7.1 sync at the owner's request. Original individual rationale is not documented.

**Benefits and trade-offs:** By the help text, 0 starts the decay immediately, which may shorten a damage-feedback audio effect. The exact cue and any CPU saving are unverified.

**Applicability and effectiveness:** Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump and upstream review only (2026-10-27 sync). No in-game test or measured FPS/latency result.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/cbb70417d7585d65097e96984e05bac52e2fae06/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/Sqooky/OptimizationLock/commit/9a44475aad3cd32e51938341253bd1375dfe29c6).

<a id="setting-convars-cl_disconnect_soundevent"></a>
## `ConVars/cl_disconnect_soundevent`

Name of the sound event invoked on disconnect to stop selected playing events.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `citadel.convar.stop_all_game_layer_soundevents` (active, [L1231](../../../stable-config/gameinfo.gi#L1231)) |
| Experimental | `citadel.convar.stop_all_game_layer_soundevents` (active, [L1231](../../../experimental-config/gameinfo.gi#L1231)) |
| Stock gameinfo override | `citadel.convar.stop_all_game_layer_soundevents` (active) |
| OptimizationLock pinned upstream | `citadel.convar.stop_all_game_layer_soundevents` (active) |

**Valve registration:** default `"core.stop_all_soundevents"`; bounds `not declared … not declared`; flags `defensive developmentonly`.

**Console help:** This soundevent is called to stop the desired soundevents when the game is disconnected.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains Valve’s Citadel-specific event. It is an event identifier, not a sound-quality or CPU-budget knob.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-disable_source_soundscape_trace"></a>
## `ConVars/disable_source_soundscape_trace`

Bypasses individual audio-source soundscape lookup when enabled.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (disabled, [L1018](../../../stable-config/gameinfo.gi#L1018)); `1` (active, [L1261](../../../stable-config/gameinfo.gi#L1261)) |
| Experimental | `true` (disabled, [L1018](../../../experimental-config/gameinfo.gi#L1018)); `1` (active, [L1261](../../../experimental-config/gameinfo.gi#L1261)) |
| Stock gameinfo override | `1` (active) |
| OptimizationLock pinned upstream | `true` (disabled); `1` (active) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `defensive developmentonly gamedll`.

**Console help:** Bypasses lookup of soundscapes for indvidual audio sources when enabled.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains stock 1. Valve’s own stock comment says it skips unnecessary work because this game does not use source-based DSP.

**Benefits and trade-offs:** Documented stock performance rationale, not an extra repository gain; server-module-only registration also matters for local-client claims.

**Applicability and effectiveness:** No renderer-specific applicability found. Registered in the game/server module; a client file is not evidence of changing an online server. Local/listen-server behavior needs checking. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Only the active occurrences request a value. The disabled examples do not cancel them. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-dsp_volume"></a>
## `ConVars/dsp_volume`

Audio DSP-related volume control inferred from the name; no detailed help or range is declared.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1148](../../../stable-config/gameinfo.gi#L1148)) |
| Experimental | `0` (active, [L1148](../../../experimental-config/gameinfo.gi#L1148)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active) |

**Valve registration:** default `0.8`; bounds `not declared … not declared`; flags `archive demo`.

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested 0 may suppress processed audio contribution if that path is used; it does not prove DSP processing stops or that all environmental cues remain intact.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. A saved value may supersede the file. Five archive names matched saved values on one profile (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Check launch options and persistence separately. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-reset_voice_on_input_stallout"></a>
## `ConVars/reset_voice_on_input_stallout`

When true, resets the input device after a sufficiently long gap in callbacks.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1250](../../../stable-config/gameinfo.gi#L1250)) |
| Experimental | `0` (active, [L1250](../../../experimental-config/gameinfo.gi#L1250)) |
| Stock gameinfo override | `0` (active) |
| OptimizationLock pinned upstream | `0` (active) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `userinfo`.

**Console help:** If true, resets the input device when there was a long enough hitch between callbacks.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains stock false; do not promise an automatic microphone reset on a stall.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-snd_boxverb_simd"></a>
## `ConVars/snd_boxverb_simd`

Selects the SIMD implementation of shoebox reverb processing.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L919](../../../stable-config/gameinfo.gi#L919)) |
| Experimental | `true` (active, [L919](../../../experimental-config/gameinfo.gi#L919)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly`.

**Console help:** Enable SIMD code path for shoebox reverb processor.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** OptimizationLock 3.9 requested true and suggested lower audio CPU cost.

**Benefits and trade-offs:** The request matches the registered default. Other layers and actual processor use are unknown. No audio CPU saving was measured.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump and upstream review only (2026-11-04 sync). No in-game test or measured FPS/latency result.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/1dbf67941fff4c92881119f92b548f13c5175225/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/Sqooky/OptimizationLock/commit/7d2cb2b171c77637e4b4c7d276efc6ff9c036d4e); [evidence 4](https://github.com/ghempy53/deadlock-config/pull/105).

<a id="setting-convars-snd_diffusor_simd"></a>
## `ConVars/snd_diffusor_simd`

Valve help: enables the SIMD code path for the diffusor processor. Default false, requested true.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L920](../../../stable-config/gameinfo.gi#L920)) |
| Experimental | `true` (active, [L920](../../../experimental-config/gameinfo.gi#L920)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `defensive developmentonly`.

**Console help:** Enable SIMD code path for diffusor processor.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Added by OptimizationLock 3.9 next to snd_boxverb_simd, with an upstream comment assuming the same CPU benefit; both configs take it with the 3.9 sync at the owner's request.

**Benefits and trade-offs:** The requested SIMD path differs from the registered default. Compare audio CPU cost, crackle and dropouts under identical loads. No measurement is available.

**Applicability and effectiveness:** No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump and upstream review only (2026-11-04 sync). No in-game test or measured FPS/latency result.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/1dbf67941fff4c92881119f92b548f13c5175225/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/Sqooky/OptimizationLock/commit/7d2cb2b171c77637e4b4c7d276efc6ff9c036d4e).

<a id="setting-convars-snd_enable_subgraph_corenull_passthrough"></a>
## `ConVars/snd_enable_subgraph_corenull_passthrough`

Registered audio graph setting with no descriptive help; meaning of the corenull pass-through path is unresolved.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L921](../../../stable-config/gameinfo.gi#L921)) |
| Experimental | `false` (active, [L921](../../../experimental-config/gameinfo.gi#L921)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly`.

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** No basis in the pinned sources for the inherited claim that false improves performance.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-snd_envelope_rate"></a>
## `ConVars/snd_envelope_rate`

Stock comment identifies a sound-volume rate-change limiter; exact units and scaling are not documented.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `100.0` (active, [L1274](../../../stable-config/gameinfo.gi#L1274)) |
| Experimental | `100.0` (active, [L1274](../../../experimental-config/gameinfo.gi#L1274)) |
| Stock gameinfo override | `100.0` (active) |
| OptimizationLock pinned upstream | `100.0` (active) |

**Valve registration:** default `0.9`; bounds `not declared … not declared`; flags `cheat`.

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains stock 100.0 versus declared 0.9. It is not evidence of faster audio or lower latency.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-snd_event_browser_default_stack"></a>
## `ConVars/snd_event_browser_default_stack`

Absent from the dump but set by Valve stock; the name suggests default event-browser sound stack. Registration and exact tooling behavior remain unresolved.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `citadel_default_3d` (active, [L1232](../../../stable-config/gameinfo.gi#L1232)) |
| Experimental | `citadel_default_3d` (active, [L1232](../../../experimental-config/gameinfo.gi#L1232)) |
| Stock gameinfo override | `citadel_default_3d` (active) |
| OptimizationLock pinned upstream | `citadel_default_3d` (active) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Stock provenance argues against assuming removal from one missing dump entry. No gameplay performance effect is established.

**Applicability and effectiveness:** Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-snd_event_browser_focus_events"></a>
## `ConVars/snd_event_browser_focus_events`

Absent from the dump but set by Valve stock; the name suggests event-browser event focus. Registration and exact tooling behavior remain unresolved.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L1292](../../../stable-config/gameinfo.gi#L1292)) |
| Experimental | `true` (active, [L1292](../../../experimental-config/gameinfo.gi#L1292)) |
| Stock gameinfo override | `true` (active) |
| OptimizationLock pinned upstream | `true` (active) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Stock provenance argues against assuming removal from one missing dump entry. No gameplay performance effect is established.

**Applicability and effectiveness:** Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-snd_mixahead"></a>
## `ConVars/snd_mixahead`

Registered without explanatory help. Upstream treats it as an audio mixing lead-time setting, but units and modern path semantics are not defined by the pinned dump.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0.01` (active, [L922](../../../stable-config/gameinfo.gi#L922)) |
| Experimental | `0.01` (active, [L922](../../../experimental-config/gameinfo.gi#L922)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0.01` (active) |

**Valve registration:** default `0.001`; bounds `not declared … not declared`; flags `archive snapshot_ignored`.

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** OptimizationLock’s 0.05 request through 3.8 changed to 0.01 in 3.9. The older owner readback cannot establish the current value.

**Benefits and trade-offs:** Requested 0.01 versus 0.001 must not be stated as a measured latency change or as imperceptible. Measure end-to-end audio timing and dropouts before drawing that conclusion.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. A saved value may supersede the file. Five archive names matched saved values on one profile (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Check launch options and persistence separately. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Owner Hideout probe on 2026-11-03, build 6842. Live value matched saved 0.001, different from the file request. The file requested 0.05 then and requests 0.01 now. Current precedence untested.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/1dbf67941fff4c92881119f92b548f13c5175225/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/Sqooky/OptimizationLock/commit/7d2cb2b171c77637e4b4c7d276efc6ff9c036d4e); [evidence 4](https://github.com/ghempy53/deadlock-config/blob/aa3f4610b1dd6c04bc5c1c81859fc36ff0350cac/docs/research/OWNER-PROBE-2026-11-03.md); [evidence 5](https://github.com/ghempy53/deadlock-config/pull/105).

<a id="setting-convars-snd_report_audio_nan"></a>
## `ConVars/snd_report_audio_nan`

Name suggests reporting invalid non-number audio values; no detailed help is present.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L1238](../../../stable-config/gameinfo.gi#L1238)) |
| Experimental | `1` (active, [L1238](../../../experimental-config/gameinfo.gi#L1238)) |
| Stock gameinfo override | `1` (active) |
| OptimizationLock pinned upstream | `1` (active) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `release`.

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains stock true for a diagnostic path. It does not itself improve audio quality or FPS.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-snd_sos_max_event_base_depth"></a>
## `ConVars/snd_sos_max_event_base_depth`

Name suggests maximum base-event nesting depth in the sound-operator system; the dump does not describe the hierarchy or limits.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `10` (active, [L1241](../../../stable-config/gameinfo.gi#L1241)) |
| Experimental | `10` (active, [L1241](../../../experimental-config/gameinfo.gi#L1241)) |
| Stock gameinfo override | `10` (active) |
| OptimizationLock pinned upstream | `10` (active) |

**Valve registration:** default `4`; bounds `not declared … not declared`; flags `defensive developmentonly`.

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains stock 10 rather than declared 4; no direct CPU or audio-fidelity claim is supported.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-snd_soundmixer"></a>
## `ConVars/snd_soundmixer`

Selects a named sound mix; the requested Default_Mix matches Valve stock and declared default.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `Default_Mix` (active, [L1286](../../../stable-config/gameinfo.gi#L1286)) |
| Experimental | `Default_Mix` (active, [L1286](../../../experimental-config/gameinfo.gi#L1286)) |
| Stock gameinfo override | `Default_Mix` (active) |
| OptimizationLock pinned upstream | `Default_Mix` (active) |

**Valve registration:** default `"Default_Mix"`; bounds `not declared … not declared`; flags `defensive developmentonly`.

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** No mix-specific cost or perceptual change is established by this pin.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-snd_soundmixer_update_maximum_frame_rate"></a>
## `ConVars/snd_soundmixer_update_maximum_frame_rate`

Name/stock placement suggest a maximum update rate for the sound mixer; no detailed help or zero semantics are provided.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1275](../../../stable-config/gameinfo.gi#L1275)) |
| Experimental | `0` (active, [L1275](../../../experimental-config/gameinfo.gi#L1275)) |
| Stock gameinfo override | `0` (active) |
| OptimizationLock pinned upstream | `0` (active) |

**Valve registration:** default `10`; bounds `not declared … not declared`; flags `cheat`.

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains stock 0. Do not infer zero disables mixing or guarantees unrestricted updates without runtime evidence.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-snd_soundmixer_version"></a>
## `ConVars/snd_soundmixer_version`

Sound-mixer implementation/version selector inferred from the name; no mode descriptions are published in the dump.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `2` (active, [L923](../../../stable-config/gameinfo.gi#L923)) |
| Experimental | `2` (active, [L923](../../../experimental-config/gameinfo.gi#L923)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `2` (active) |

**Valve registration:** default `2`; bounds `not declared … not declared`; flags `defensive developmentonly`.

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested 2 equals the declared default. It is not an established extra optimization.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-snd_steamaudio_active_hrtf"></a>
## `ConVars/snd_steamaudio_active_hrtf`

Index of the active head-related transfer function.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1216](../../../stable-config/gameinfo.gi#L1216)) |
| Experimental | `0` (active, [L1216](../../../experimental-config/gameinfo.gi#L1216)) |
| Stock gameinfo override | `0` (active) |
| OptimizationLock pinned upstream | `0` (active) |

**Valve registration:** default `0`; bounds `not declared … not declared`; flags `developmentonly`.

**Console help:** Index of active HRTF.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains stock 0. Index 0 is not proof of no HRTF or a particular channel layout; mappings are not documented.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-snd_steamaudio_baked_dimensions_probelookup_usealternate"></a>
## `ConVars/snd_steamaudio_baked_dimensions_probelookup_usealternate`

Selects an alternate listener-dimensions lookup using a k-d tree of probe positions.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L1226](../../../stable-config/gameinfo.gi#L1226)) |
| Experimental | `1` (active, [L1226](../../../experimental-config/gameinfo.gi#L1226)) |
| Stock gameinfo override | `1` (active) |
| OptimizationLock pinned upstream | `1` (active) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `defensive developmentonly`.

**Console help:** Use alternate probe lookup algorithm to query dimensions for listener position based on kd-tree of probe points.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains stock true; lookup implementation is documented, but a frame-time improvement over stock is not.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-snd_steamaudio_custombake_dimensions_outsidefield_bake_enabled"></a>
## `ConVars/snd_steamaudio_custombake_dimensions_outsidefield_bake_enabled`

Valve console help: Enable baking outside field for probes baking custom dimensions data.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1228](../../../stable-config/gameinfo.gi#L1228)) |
| Experimental | `0` (active, [L1228](../../../experimental-config/gameinfo.gi#L1228)) |
| Stock gameinfo override | `0` (active) |
| OptimizationLock pinned upstream | `0` (active) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly`.

**Console help:** Enable baking outside field for probes baking custom dimensions data.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains Valve stock custom probe-baking policy. These names/help describe data generation, not a direct live audio quality or FPS switch.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-snd_steamaudio_custombake_dimensions_size_and_inout_bake_enabled"></a>
## `ConVars/snd_steamaudio_custombake_dimensions_size_and_inout_bake_enabled`

Valve console help: Enable baking size and inout data for probes when baking custom dimensions data.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L1227](../../../stable-config/gameinfo.gi#L1227)) |
| Experimental | `1` (active, [L1227](../../../experimental-config/gameinfo.gi#L1227)) |
| Stock gameinfo override | `1` (active) |
| OptimizationLock pinned upstream | `1` (active) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly`.

**Console help:** Enable baking size and inout data for probes when baking custom dimensions data.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains Valve stock custom probe-baking policy. These names/help describe data generation, not a direct live audio quality or FPS switch.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-snd_steamaudio_custombake_dimensions_smallsizefield_bake_enabled"></a>
## `ConVars/snd_steamaudio_custombake_dimensions_smallsizefield_bake_enabled`

Valve console help: Enable baking insize size field for probes when baking custom dimensions data.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1229](../../../stable-config/gameinfo.gi#L1229)) |
| Experimental | `0` (active, [L1229](../../../experimental-config/gameinfo.gi#L1229)) |
| Stock gameinfo override | `0` (active) |
| OptimizationLock pinned upstream | `0` (active) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly`.

**Console help:** Enable baking insize size field for probes when baking custom dimensions data.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains Valve stock custom probe-baking policy. These names/help describe data generation, not a direct live audio quality or FPS switch.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-snd_steamaudio_dimensions_grid_height_max"></a>
## `ConVars/snd_steamaudio_dimensions_grid_height_max`

Maximum height from the ground in meters for adding probes above the initial layer.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `100` (active, [L1225](../../../stable-config/gameinfo.gi#L1225)) |
| Experimental | `100` (active, [L1225](../../../experimental-config/gameinfo.gi#L1225)) |
| Stock gameinfo override | `100` (active) |
| OptimizationLock pinned upstream | `100` (active) |

**Valve registration:** default `100`; bounds `not declared … not declared`; flags `defensive developmentonly`.

**Console help:** The maximum height (from the ground) we allow probes to be added above the initial layer. (meters)

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains stock 100. Primarily probe-generation data; no runtime performance improvement follows from this pin.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-snd_steamaudio_dimensions_max_ray_length"></a>
## `ConVars/snd_steamaudio_dimensions_max_ray_length`

Maximum ray length for dimensions-size/enclosure calculations in game units; 0 disables the limit.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `2500` (active, [L1230](../../../stable-config/gameinfo.gi#L1230)) |
| Experimental | `2500` (active, [L1230](../../../experimental-config/gameinfo.gi#L1230)) |
| Stock gameinfo override | `2500` (active) |
| OptimizationLock pinned upstream | `2500` (active) |

**Valve registration:** default `0`; bounds `not declared … not declared`; flags `defensive developmentonly`.

**Console help:** 0 is disabled, but otherwise sets a limit the maximum ray size in the dimension size calculation. Used to model the enclosure algorithm. Game units

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains stock 2500. It bounds a calculation rather than muting or shortening every audible sound.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-snd_steamaudio_enable_custom_hrtf"></a>
## `ConVars/snd_steamaudio_enable_custom_hrtf`

Allows loading custom head-related transfer functions.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1215](../../../stable-config/gameinfo.gi#L1215)) |
| Experimental | `0` (active, [L1215](../../../experimental-config/gameinfo.gi#L1215)) |
| Stock gameinfo override | `0` (active) |
| OptimizationLock pinned upstream | `0` (active) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `defensive developmentonly`.

**Console help:** Enable custom HRTF loading.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Stock requests custom HRTF loading off. Other HRTF spatial audio paths may remain available.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-snd_steamaudio_enable_pathing"></a>
## `ConVars/snd_steamaudio_enable_pathing`

Global sound-stack gate for Steam Audio pathing.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1219](../../../stable-config/gameinfo.gi#L1219)); `0` (active, [L1222](../../../stable-config/gameinfo.gi#L1222)) |
| Experimental | `0` (active, [L1219](../../../experimental-config/gameinfo.gi#L1219)); `0` (active, [L1222](../../../experimental-config/gameinfo.gi#L1222)) |
| Stock gameinfo override | `0` (active); `0` (active) |
| OptimizationLock pinned upstream | `0` (active); `0` (active) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `cheat`.

**Console help:** This variable is checked by soundstack to globally enabling pathing for audio processing.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Valve stock contains two identical 0 assignments; both configs retain that duplication.

**Benefits and trade-offs:** Identical repeated values are not separate reductions. No inference that all positional audio is disabled is justified.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Multiple active occurrences are preserved; no engine winner is assumed. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-snd_steamaudio_enable_reverb"></a>
## `ConVars/snd_steamaudio_enable_reverb`

Enables the Steam Audio reverb processor.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1220](../../../stable-config/gameinfo.gi#L1220)) |
| Experimental | `0` (active, [L1220](../../../experimental-config/gameinfo.gi#L1220)) |
| Stock gameinfo override | `0` (active) |
| OptimizationLock pinned upstream | `0` (active) |

**Valve registration:** default `0`; bounds `not declared … not declared`; flags `release`.

**Console help:** Enable Steam Audio Reverb processor.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains Valve stock 0. Other reverb settings are conditional on their processors; this does not prove all reverb in Deadlock is absent.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-snd_steamaudio_invalid_path_length"></a>
## `ConVars/snd_steamaudio_invalid_path_length`

Path-length fallback in inches; Valve explicitly says 0 uses direct distance.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0.0` (active, [L1223](../../../stable-config/gameinfo.gi#L1223)) |
| Experimental | `0.0` (active, [L1223](../../../experimental-config/gameinfo.gi#L1223)) |
| Stock gameinfo override | `0.0` (active) |
| OptimizationLock pinned upstream | `0.0` (active) |

**Valve registration:** default `0`; bounds `not declared … not declared`; flags `defensive developmentonly`.

**Console help:** Path length of invalid path in inches. Set this to .0 to use direct distance as path length.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains stock 0.0. No independent gameplay-performance improvement is established.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-snd_steamaudio_ir_duration"></a>
## `ConVars/snd_steamaudio_ir_duration`

Time between sound emission and the final audible Steam Audio reflection.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1.0` (active, [L1154](../../../stable-config/gameinfo.gi#L1154)) |
| Experimental | `1.0` (active, [L1154](../../../experimental-config/gameinfo.gi#L1154)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1.0` (active) |

**Valve registration:** default `2`; bounds `not declared … not declared`; flags `cheat`.

**Console help:** The time delay between a sound being emitted and the last audible reflection in Steam Audio.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested 1.0 versus 2 may shorten the reflection impulse response if used. The dump does not explicitly label the time unit; actual acoustic and CPU effects are unverified.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-snd_steamaudio_load_dimensions_data"></a>
## `ConVars/snd_steamaudio_load_dimensions_data`

Controls loading precomputed Steam Audio dimensions data.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L1211](../../../stable-config/gameinfo.gi#L1211)) |
| Experimental | `1` (active, [L1211](../../../experimental-config/gameinfo.gi#L1211)) |
| Stock gameinfo override | `1` (active) |
| OptimizationLock pinned upstream | `1` (active) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly`.

**Console help:** If set, baked dimensions data is loaded.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains Valve stock loading policy. Whether this dataset is available/used and the resulting memory/work savings were not measured; loading data and enabling a processor are separate controls.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-snd_steamaudio_load_materials_data"></a>
## `ConVars/snd_steamaudio_load_materials_data`

Controls loading precomputed Steam Audio materials data.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1212](../../../stable-config/gameinfo.gi#L1212)) |
| Experimental | `0` (active, [L1212](../../../experimental-config/gameinfo.gi#L1212)) |
| Stock gameinfo override | `0` (active) |
| OptimizationLock pinned upstream | `0` (active) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly`.

**Console help:** If set, baked materials data is loaded.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains Valve stock loading policy. Whether this dataset is available/used and the resulting memory/work savings were not measured; loading data and enabling a processor are separate controls.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-snd_steamaudio_load_occlusion_data"></a>
## `ConVars/snd_steamaudio_load_occlusion_data`

Controls loading precomputed Steam Audio occlusion data.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1210](../../../stable-config/gameinfo.gi#L1210)) |
| Experimental | `0` (active, [L1210](../../../experimental-config/gameinfo.gi#L1210)) |
| Stock gameinfo override | `0` (active) |
| OptimizationLock pinned upstream | `0` (active) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly`.

**Console help:** If set, baked occlusion data is loaded.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains Valve stock loading policy. Whether this dataset is available/used and the resulting memory/work savings were not measured; loading data and enabling a processor are separate controls.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-snd_steamaudio_load_pathing_data"></a>
## `ConVars/snd_steamaudio_load_pathing_data`

Controls loading precomputed Steam Audio pathing data.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1209](../../../stable-config/gameinfo.gi#L1209)) |
| Experimental | `0` (active, [L1209](../../../experimental-config/gameinfo.gi#L1209)) |
| Stock gameinfo override | `0` (active) |
| OptimizationLock pinned upstream | `0` (active) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly`.

**Console help:** If set, baked pathing data is loaded. Steam Audio Hammer entities can successfully use pathing in this case.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains Valve stock loading policy. Whether this dataset is available/used and the resulting memory/work savings were not measured; loading data and enabling a processor are separate controls.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-snd_steamaudio_load_reverb_data"></a>
## `ConVars/snd_steamaudio_load_reverb_data`

Controls loading precomputed Steam Audio reverb data.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1208](../../../stable-config/gameinfo.gi#L1208)) |
| Experimental | `0` (active, [L1208](../../../experimental-config/gameinfo.gi#L1208)) |
| Stock gameinfo override | `0` (active) |
| OptimizationLock pinned upstream | `0` (active) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly`.

**Console help:** If set, baked reverb data is loaded. Reset it to zero during an format changes of baked data until all data is updated.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains Valve stock loading policy. Whether this dataset is available/used and the resulting memory/work savings were not measured; loading data and enabling a processor are separate controls.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-snd_steamaudio_max_occlusion_samples"></a>
## `ConVars/snd_steamaudio_max_occlusion_samples`

Maximum rays for Steam Audio volumetric occlusion, not a reverb sample count.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `32` (active, [L861](../../../stable-config/gameinfo.gi#L861)) |
| Experimental | `32` (active, [L861](../../../experimental-config/gameinfo.gi#L861)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `32` (active) |

**Valve registration:** default `64`; bounds `not declared … not declared`; flags `cheat`.

**Console help:** The maximum number of rays that can be traced for volumetric occlusion by Steam Audio.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested 32 halves the declared ray ceiling of 64 if that processor runs. Potential occlusion detail/cost changes need listening and profiling; there is no measured benefit.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-snd_steamaudio_max_probes_customdata_dimensions"></a>
## `ConVars/snd_steamaudio_max_probes_customdata_dimensions`

Maximum probe count when baking custom dimensions data.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `100000` (active, [L1224](../../../stable-config/gameinfo.gi#L1224)) |
| Experimental | `100000` (active, [L1224](../../../experimental-config/gameinfo.gi#L1224)) |
| Stock gameinfo override | `100000` (active) |
| OptimizationLock pinned upstream | `100000` (active) |

**Valve registration:** default `4294967295`; bounds `not declared … not declared`; flags `defensive developmentonly`.

**Console help:** Maximum number of probes to create when baking custom data (dimensions).

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains stock 100000. This is a bake-time/tooling limit, not evidence of a client runtime audio-thread cap or an in-match FPS gain.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-snd_steamaudio_num_diffuse_samples"></a>
## `ConVars/snd_steamaudio_num_diffuse_samples`

Number of directions considered for Steam Audio ray bounces.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `512` (active, [L862](../../../stable-config/gameinfo.gi#L862)) |
| Experimental | `512` (active, [L862](../../../experimental-config/gameinfo.gi#L862)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `512` (active) |

**Valve registration:** default `2048`; bounds `not declared … not declared`; flags `cheat`.

**Console help:** The number of directions considered for ray bounce by Steam Audio.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** The request of 512 versus 2048 may reduce directional simulation work if used. Stock requests some Steam Audio paths off. Audibility and CPU impact are unverified.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-snd_steamaudio_num_threads"></a>
## `ConVars/snd_steamaudio_num_threads`

Number of threads used for real-time Steam Audio reflection processing.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `4` (active, [L924](../../../stable-config/gameinfo.gi#L924)) |
| Experimental | `4` (active, [L924](../../../experimental-config/gameinfo.gi#L924)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `4` (active) |

**Valve registration:** default `2`; bounds `not declared … not declared`; flags `cheat`.

**Console help:** Sets the number of threads used for realtime reflection by Steam Audio.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested 4 differs from declared 2; the stable inline default 4 is stale. More audio threads do not guarantee better frame times, especially if the reflection path is inactive.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-snd_steamaudio_pathing_order"></a>
## `ConVars/snd_steamaudio_pathing_order`

Directional detail order for simulated Steam Audio pathing.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `3` (active, [L1217](../../../stable-config/gameinfo.gi#L1217)) |
| Experimental | `3` (active, [L1217](../../../experimental-config/gameinfo.gi#L1217)) |
| Stock gameinfo override | `3` (active) |
| OptimizationLock pinned upstream | `3` (active) |

**Valve registration:** default `1`; bounds `not declared … not declared`; flags `cheat`.

**Console help:** The amount of directional detail in the simulated by Steam Audio.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Stock requests 3 and sets snd_steamaudio_enable_pathing to 0 twice. The active sound path, spatial quality and CPU cost require observation.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-snd_steamaudio_pathing_order_rendering"></a>
## `ConVars/snd_steamaudio_pathing_order_rendering`

Directional detail order for rendered Steam Audio pathing.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `3` (active, [L1218](../../../stable-config/gameinfo.gi#L1218)) |
| Experimental | `3` (active, [L1218](../../../experimental-config/gameinfo.gi#L1218)) |
| Stock gameinfo override | `3` (active) |
| OptimizationLock pinned upstream | `3` (active) |

**Valve registration:** default `1`; bounds `not declared … not declared`; flags `cheat`.

**Console help:** The amount of directional detail in the rendered audio by Steam Audio.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Stock requests 3 and sets snd_steamaudio_enable_pathing to 0 twice. The active sound path, spatial quality and CPU cost require observation.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-snd_steamaudio_reverb_level_db"></a>
## `ConVars/snd_steamaudio_reverb_level_db`

Output volume of the Steam Audio reverb processor, in dB.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `-6` (active, [L1221](../../../stable-config/gameinfo.gi#L1221)) |
| Experimental | `-6` (active, [L1221](../../../experimental-config/gameinfo.gi#L1221)) |
| Stock gameinfo override | `-6` (active) |
| OptimizationLock pinned upstream | `-6` (active) |

**Valve registration:** default `-3`; bounds `not declared … not declared`; flags `release`.

**Console help:** Adjust overall volume (dB) of the output from Steam Audio Reverb processor.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains stock -6. This is conditional on an active reverb processor; reducing level is not proof that processing work stops.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-snd_steamaudio_reverb_order_rendering"></a>
## `ConVars/snd_steamaudio_reverb_order_rendering`

Ambisonics order for convolution reverb: Valve documents order 0 as one channel and order 1 as four channels.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L925](../../../stable-config/gameinfo.gi#L925)) |
| Experimental | `0` (active, [L925](../../../experimental-config/gameinfo.gi#L925)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active) |

**Valve registration:** default `1`; bounds `not declared … not declared`; flags `defensive developmentonly`.

**Console help:** Ambisonics order to use for convolution reverb. 0th order = 1 channel, 1st order = 4 channels.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested 0 can reduce directional reverb detail if this path runs; it does not make all game audio mono. Stock snd_steamaudio_enable_reverb 0 may make it irrelevant.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-snd_steamaudio_reverb_update_rate"></a>
## `ConVars/snd_steamaudio_reverb_update_rate`

Maximum reverb update rate in Hz.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `10` (active, [L1155](../../../stable-config/gameinfo.gi#L1155)) |
| Experimental | `10` (active, [L1155](../../../experimental-config/gameinfo.gi#L1155)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `10` (active) |

**Valve registration:** default `30`; bounds `not declared … not declared`; flags `defensive developmentonly`.

**Console help:** Set the maximum update rate (in Hz) for reverb.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** The requested 10 may update active reverb less often than 30. Stock requests the Steam Audio reverb processor off. Processor use and CPU cost are unknown.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-snd_ui_positional"></a>
## `ConVars/snd_ui_positional`

Name and Valve stock comments identify spatial positioning of UI audio; exact implementation is not described.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L926](../../../stable-config/gameinfo.gi#L926)); `1` (active, [L1270](../../../stable-config/gameinfo.gi#L1270)) |
| Experimental | `false` (active, [L926](../../../experimental-config/gameinfo.gi#L926)); `1` (active, [L1270](../../../experimental-config/gameinfo.gi#L1270)) |
| Stock gameinfo override | `1` (active) |
| OptimizationLock pinned upstream | `false` (active); `1` (active) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `cheat developmentonly`.

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** The inherited tweak sets false, but the later Valve stock tail sets 1. Preserve both occurrences and report their order; this audit did not establish which value the engine applies.

**Benefits and trade-offs:** Do not claim UI spatialization is currently disabled or that this line saves CPU. Query runtime state before and after menus and a full restart.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Multiple active occurrences are preserved; no engine winner is assumed. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-snd_ui_spatialization_spread"></a>
## `ConVars/snd_ui_spatialization_spread`

Controls UI-audio spatialization spread, according to the stock section comment; scaling/units are undocumented.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `2.4` (active, [L1271](../../../stable-config/gameinfo.gi#L1271)) |
| Experimental | `2.4` (active, [L1271](../../../experimental-config/gameinfo.gi#L1271)) |
| Stock gameinfo override | `2.4` (active) |
| OptimizationLock pinned upstream | `2.4` (active) |

**Valve registration:** default `1`; bounds `not declared … not declared`; flags `cheat developmentonly`.

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains stock 2.4; perceived spread and interaction with snd_ui_positional require a listening test, not an assumed optimization.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-sos_use_guid_filter"></a>
## `ConVars/sos_use_guid_filter`

Name suggests GUID-based filtering in the sound-operator system; exact purpose is undocumented.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L1242](../../../stable-config/gameinfo.gi#L1242)) |
| Experimental | `1` (active, [L1242](../../../experimental-config/gameinfo.gi#L1242)) |
| Stock gameinfo override | `1` (active) |
| OptimizationLock pinned upstream | `1` (active) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly gamedll replicated`.

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains stock true; no repository-specific gain or changed audible behavior is established.

**Applicability and effectiveness:** No renderer-specific applicability found. Replicated: server authority may replace a local request online; startup assignment does not prove online value. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-speaker_config-default"></a>
## `ConVars/speaker_config/default`

Structured gameinfo default metadata for speaker_config; this is not a separate ConVar named default. Declares a game-specific default override, distinct from the console registration default.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1281](../../../stable-config/gameinfo.gi#L1281)) |
| Experimental | `0` (active, [L1281](../../../experimental-config/gameinfo.gi#L1281)) |
| Stock gameinfo override | `0` (active) |
| OptimizationLock pinned upstream | `0` (active) |

**Parent ConVar `speaker_config` registration:** default `-1`; bounds `not declared … not declared`; flags `archive`.

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**UI binding** in `popup_settings.xml`. Check saved and live values after changing this control.

**Why retained / provenance:** Retains the pinned stock gameinfo assignment. No repository-specific optimization rationale is documented or needed for retaining it.

**Benefits and trade-offs:** No measured FPS, memory or latency benefit is established. Tool settings can alter compiled assets when used in a build; metadata changes can affect initialization and compatibility. Preserve the owner-approved file until individually tested.

**Applicability and effectiveness:** Applies to the parent ConVar registration/settings object. Exact load order versus saved values is unverified. No client/server module scope is established by these flags alone. A saved value may supersede the file. Five archive names matched saved values on one profile (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Check launch options and persistence separately. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** Stock/upstream assignment observed in pinned files; inferred or unknown semantics are explicitly labelled. Static source comparison only; no in-game or tool-build test performed in this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi#L632); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi#L1476).

<a id="setting-convars-speaker_config-max"></a>
## `ConVars/speaker_config/max`

Structured gameinfo max metadata for speaker_config; this is not a separate ConVar named max. Declares an upper bound override.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `2` (active, [L1282](../../../stable-config/gameinfo.gi#L1282)) |
| Experimental | `2` (active, [L1282](../../../experimental-config/gameinfo.gi#L1282)) |
| Stock gameinfo override | `2` (active) |
| OptimizationLock pinned upstream | `2` (active) |

**Parent ConVar `speaker_config` registration:** default `-1`; bounds `not declared … not declared`; flags `archive`.

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**UI binding** in `popup_settings.xml`. Check saved and live values after changing this control.

**Why retained / provenance:** Retains the pinned stock gameinfo assignment. No repository-specific optimization rationale is documented or needed for retaining it.

**Benefits and trade-offs:** No measured FPS, memory or latency benefit is established. Tool settings can alter compiled assets when used in a build; metadata changes can affect initialization and compatibility. Preserve the owner-approved file until individually tested.

**Applicability and effectiveness:** Applies to the parent ConVar registration/settings object. Exact load order versus saved values is unverified. No client/server module scope is established by these flags alone. A saved value may supersede the file. Five archive names matched saved values on one profile (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Check launch options and persistence separately. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** Stock/upstream assignment observed in pinned files; inferred or unknown semantics are explicitly labelled. Static source comparison only; no in-game or tool-build test performed in this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi#L633); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi#L1477).

<a id="setting-convars-speaker_config-min"></a>
## `ConVars/speaker_config/min`

Structured gameinfo min metadata for speaker_config; this is not a separate ConVar named min. Declares a lower bound override.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1280](../../../stable-config/gameinfo.gi#L1280)) |
| Experimental | `0` (active, [L1280](../../../experimental-config/gameinfo.gi#L1280)) |
| Stock gameinfo override | `0` (active) |
| OptimizationLock pinned upstream | `0` (active) |

**Parent ConVar `speaker_config` registration:** default `-1`; bounds `not declared … not declared`; flags `archive`.

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**UI binding** in `popup_settings.xml`. Check saved and live values after changing this control.

**Why retained / provenance:** Retains the pinned stock gameinfo assignment. No repository-specific optimization rationale is documented or needed for retaining it.

**Benefits and trade-offs:** No measured FPS, memory or latency benefit is established. Tool settings can alter compiled assets when used in a build; metadata changes can affect initialization and compatibility. Preserve the owner-approved file until individually tested.

**Applicability and effectiveness:** Applies to the parent ConVar registration/settings object. Exact load order versus saved values is unverified. No client/server module scope is established by these flags alone. A saved value may supersede the file. Five archive names matched saved values on one profile (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Check launch options and persistence separately. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** Stock/upstream assignment observed in pinned files; inferred or unknown semantics are explicitly labelled. Static source comparison only; no in-game or tool-build test performed in this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi#L631); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi#L1475).

<a id="setting-convars-update_voices_low_priority"></a>
## `ConVars/update_voices_low_priority`

Name suggests lower-priority updates for audio voices; the dump does not define what priority or voice category means.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L1160](../../../stable-config/gameinfo.gi#L1160)) |
| Experimental | `true` (active, [L1160](../../../experimental-config/gameinfo.gi#L1160)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `defensive developmentonly`.

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** No evidence that true only affects cosmetic audio or improves frame times. Scheduling and audible delay/dropouts require profiling/listening.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-voice_always_sample_mic-default"></a>
## `ConVars/voice_always_sample_mic/default`

Gameinfo default metadata for voice_always_sample_mic. The written 0 matches the registration default false under boolean normalization. The version field and saved profile may also matter.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1247](../../../stable-config/gameinfo.gi#L1247)) |
| Experimental | `0` (active, [L1247](../../../experimental-config/gameinfo.gi#L1247)) |
| Stock gameinfo override | `0` (active) |
| OptimizationLock pinned upstream | `0` (active) |

**Parent ConVar `voice_always_sample_mic` registration:** default `false`; bounds `not declared … not declared`; flags `archive`.

**Console help:** When enabled, open the voip audio input stream when the application launches.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains the pinned stock gameinfo assignment. No repository-specific optimization rationale is documented or needed for retaining it.

**Benefits and trade-offs:** No measured FPS, memory or latency benefit is established. Tool settings can alter compiled assets when used in a build; metadata changes can affect initialization and compatibility. Preserve the owner-approved file until individually tested.

**Applicability and effectiveness:** Applies to the parent ConVar registration/settings object. Exact load order versus saved values is unverified. No client/server module scope is established by these flags alone. A saved value may supersede the file. Five archive names matched saved values on one profile (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Check launch options and persistence separately. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** Stock/upstream assignment observed in pinned files; inferred or unknown semantics are explicitly labelled. Static source comparison only; no in-game or tool-build test performed in this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi#L598); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi#L1442).

<a id="setting-convars-voice_always_sample_mic-version"></a>
## `ConVars/voice_always_sample_mic/version`

Structured gameinfo version metadata for voice_always_sample_mic; this is not a separate ConVar named version. A settings-version marker; migration/reset semantics are undocumented in this snapshot.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `2` (active, [L1246](../../../stable-config/gameinfo.gi#L1246)) |
| Experimental | `2` (active, [L1246](../../../experimental-config/gameinfo.gi#L1246)) |
| Stock gameinfo override | `2` (active) |
| OptimizationLock pinned upstream | `2` (active) |

**Parent ConVar `voice_always_sample_mic` registration:** default `false`; bounds `not declared … not declared`; flags `archive`.

**Console help:** When enabled, open the voip audio input stream when the application launches.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains the pinned stock gameinfo assignment. No repository-specific optimization rationale is documented or needed for retaining it.

**Benefits and trade-offs:** No measured FPS, memory or latency benefit is established. Tool settings can alter compiled assets when used in a build; metadata changes can affect initialization and compatibility. Preserve the owner-approved file until individually tested.

**Applicability and effectiveness:** Applies to the parent ConVar registration/settings object. Exact load order versus saved values is unverified. No client/server module scope is established by these flags alone. A saved value may supersede the file. Five archive names matched saved values on one profile (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Check launch options and persistence separately. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** Stock/upstream assignment observed in pinned files; inferred or unknown semantics are explicitly labelled. Static source comparison only; no in-game or tool-build test performed in this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi#L597); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi#L1441).

<a id="setting-convars-voice_in_process"></a>
## `ConVars/voice_in_process`

Voice-processing placement switch inferred from the name; the dump provides no architecture details.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L1235](../../../stable-config/gameinfo.gi#L1235)) |
| Experimental | `1` (active, [L1235](../../../experimental-config/gameinfo.gi#L1235)) |
| Stock gameinfo override | `1` (active) |
| OptimizationLock pinned upstream | `1` (active) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `defensive developmentonly`.

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains stock 1; no microphone latency, reliability, or CPU improvement is established.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-voice_input_stallout"></a>
## `ConVars/voice_input_stallout`

Time before microphone input is treated as stalled and needing reset; units are not explicitly given by the dump.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0.5` (active, [L1251](../../../stable-config/gameinfo.gi#L1251)) |
| Experimental | `0.5` (active, [L1251](../../../experimental-config/gameinfo.gi#L1251)) |
| Stock gameinfo override | `0.5` (active) |
| OptimizationLock pinned upstream | `0.5` (active) |

**Valve registration:** default `2`; bounds `not declared … not declared`; flags `userinfo`.

**Console help:** Time before we consider a mic stalled out and need to reset it.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains stock 0.5 versus declared 2; automatic reset is separately disabled by reset_voice_on_input_stallout 0.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).
