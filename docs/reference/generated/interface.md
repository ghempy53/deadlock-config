# HUD, camera, input and menus

[Reference index and evidence rules](../../SETTING-REFERENCE.md). Generated; edit the JSON annotations, not this file.

Research date 2026-12-20; Valve-data mirror build 6913. 109 unique setting paths.

## Contents

- [`ConVars/citadel_action_refresh_interval`](#setting-convars-citadel_action_refresh_interval)
- [`ConVars/citadel_ai_path_pathing_time_ms_per_tick`](#setting-convars-citadel_ai_path_pathing_time_ms_per_tick)
- [`ConVars/citadel_always_show_active_hud_stats`](#setting-convars-citadel_always_show_active_hud_stats)
- [`ConVars/citadel_boss_glow_disabled`](#setting-convars-citadel_boss_glow_disabled)
- [`ConVars/citadel_bullet_shot_offset_fade_time`](#setting-convars-citadel_bullet_shot_offset_fade_time)
- [`ConVars/citadel_camera_dist`](#setting-convars-citadel_camera_dist)
- [`ConVars/citadel_camera_height`](#setting-convars-citadel_camera_height)
- [`ConVars/citadel_camera_height_approach_speed`](#setting-convars-citadel_camera_height_approach_speed)
- [`ConVars/citadel_camera_height_ceiling_distance`](#setting-convars-citadel_camera_height_ceiling_distance)
- [`ConVars/citadel_camera_hero_fov`](#setting-convars-citadel_camera_hero_fov)
- [`ConVars/citadel_camera_listening_offset`](#setting-convars-citadel_camera_listening_offset)
- [`ConVars/citadel_camera_pitch_default`](#setting-convars-citadel_camera_pitch_default)
- [`ConVars/citadel_camera_soft_collision_angle`](#setting-convars-citadel_camera_soft_collision_angle)
- [`ConVars/citadel_camera_use_vmdl_flatten_horizontal`](#setting-convars-citadel_camera_use_vmdl_flatten_horizontal)
- [`ConVars/citadel_camera_use_vmdl_flatten_vertical`](#setting-convars-citadel_camera_use_vmdl_flatten_vertical)
- [`ConVars/citadel_camera_wobble_disable`](#setting-convars-citadel_camera_wobble_disable)
- [`ConVars/citadel_crosshair_hit_marker_duration`](#setting-convars-citadel_crosshair_hit_marker_duration)
- [`ConVars/citadel_damage_indicator_height`](#setting-convars-citadel_damage_indicator_height)
- [`ConVars/citadel_damage_indicator_radius`](#setting-convars-citadel_damage_indicator_radius)
- [`ConVars/citadel_damage_indicator_width`](#setting-convars-citadel_damage_indicator_width)
- [`ConVars/citadel_damage_offscreen_indicator_disabled`](#setting-convars-citadel_damage_offscreen_indicator_disabled)
- [`ConVars/citadel_damage_report_enable`](#setting-convars-citadel_damage_report_enable)
- [`ConVars/citadel_damage_text_batching_window_ability`](#setting-convars-citadel_damage_text_batching_window_ability)
- [`ConVars/citadel_damage_text_dynamic_emphasis`](#setting-convars-citadel_damage_text_dynamic_emphasis)
- [`ConVars/citadel_damage_text_follow_healthbar_scale`](#setting-convars-citadel_damage_text_follow_healthbar_scale)
- [`ConVars/citadel_damage_text_height_offset_far`](#setting-convars-citadel_damage_text_height_offset_far)
- [`ConVars/citadel_damage_text_height_offset_near`](#setting-convars-citadel_damage_text_height_offset_near)
- [`ConVars/citadel_damage_text_new_ability_offset_x`](#setting-convars-citadel_damage_text_new_ability_offset_x)
- [`ConVars/citadel_damage_text_new_bullet_offset_x`](#setting-convars-citadel_damage_text_new_bullet_offset_x)
- [`ConVars/citadel_damage_text_new_melee_offset_x`](#setting-convars-citadel_damage_text_new_melee_offset_x)
- [`ConVars/citadel_damage_text_new_pure_offset_x`](#setting-convars-citadel_damage_text_new_pure_offset_x)
- [`ConVars/citadel_damage_text_show_effectiveness`](#setting-convars-citadel_damage_text_show_effectiveness)
- [`ConVars/citadel_distance_mouse_move_for_minimap_drawing`](#setting-convars-citadel_distance_mouse_move_for_minimap_drawing)
- [`ConVars/citadel_enable_new_ping_particle`](#setting-convars-citadel_enable_new_ping_particle)
- [`ConVars/citadel_enable_vdata_sound_preload`](#setting-convars-citadel_enable_vdata_sound_preload)
- [`ConVars/citadel_first_person`](#setting-convars-citadel_first_person)
- [`ConVars/citadel_hideout_ball_show_juggle_count`](#setting-convars-citadel_hideout_ball_show_juggle_count)
- [`ConVars/citadel_hideout_ball_show_juggle_fx`](#setting-convars-citadel_hideout_ball_show_juggle_fx)
- [`ConVars/citadel_hideout_enable_testing_tools`](#setting-convars-citadel_hideout_enable_testing_tools)
- [`ConVars/citadel_hud_objective_health_debug_show_midboss`](#setting-convars-citadel_hud_objective_health_debug_show_midboss)
- [`ConVars/citadel_hud_objective_health_enabled`](#setting-convars-citadel_hud_objective_health_enabled)
- [`ConVars/citadel_hud_objective_health_idle_timeout`](#setting-convars-citadel_hud_objective_health_idle_timeout)
- [`ConVars/citadel_hud_unit_indicators_v2_show_distance`](#setting-convars-citadel_hud_unit_indicators_v2_show_distance)
- [`ConVars/citadel_in_world_item_panel_dpi`](#setting-convars-citadel_in_world_item_panel_dpi)
- [`ConVars/citadel_melee_shake_amplitude`](#setting-convars-citadel_melee_shake_amplitude)
- [`ConVars/citadel_melee_shake_duration`](#setting-convars-citadel_melee_shake_duration)
- [`ConVars/citadel_minimap_overlap_scan_distance`](#setting-convars-citadel_minimap_overlap_scan_distance)
- [`ConVars/citadel_minimap_trooper_size`](#setting-convars-citadel_minimap_trooper_size)
- [`ConVars/citadel_npc_force_animate_every_tick`](#setting-convars-citadel_npc_force_animate_every_tick)
- [`ConVars/citadel_orb_debug_draw_state`](#setting-convars-citadel_orb_debug_draw_state)
- [`ConVars/citadel_per_weapon_per_surface_impact_effects`](#setting-convars-citadel_per_weapon_per_surface_impact_effects)
- [`ConVars/citadel_perf_interval_report_s`](#setting-convars-citadel_perf_interval_report_s)
- [`ConVars/citadel_player_outline_enemies`](#setting-convars-citadel_player_outline_enemies)
- [`ConVars/citadel_portrait_unit_ag2_enable`](#setting-convars-citadel_portrait_unit_ag2_enable)
- [`ConVars/citadel_portrait_world_renderer_off`](#setting-convars-citadel_portrait_world_renderer_off)
- [`ConVars/citadel_roster_select_force_enable_priority_token`](#setting-convars-citadel_roster_select_force_enable_priority_token)
- [`ConVars/citadel_rp_show_dev_messages`](#setting-convars-citadel_rp_show_dev_messages)
- [`ConVars/citadel_show_minimap_reveal_indicators`](#setting-convars-citadel_show_minimap_reveal_indicators)
- [`ConVars/citadel_show_old_neutral_camp_icons`](#setting-convars-citadel_show_old_neutral_camp_icons)
- [`ConVars/citadel_show_survey`](#setting-convars-citadel_show_survey)
- [`ConVars/citadel_stuck_camera_trace_extra_length`](#setting-convars-citadel_stuck_camera_trace_extra_length)
- [`ConVars/citadel_test_ranked_summary`](#setting-convars-citadel_test_ranked_summary)
- [`ConVars/citadel_tightcamera_alternative`](#setting-convars-citadel_tightcamera_alternative)
- [`ConVars/citadel_trooper_glow_disabled`](#setting-convars-citadel_trooper_glow_disabled)
- [`ConVars/citadel_unit_status_allies_see_thru_walls`](#setting-convars-citadel_unit_status_allies_see_thru_walls)
- [`ConVars/citadel_unit_status_delta_decay_delay`](#setting-convars-citadel_unit_status_delta_decay_delay)
- [`ConVars/citadel_unit_status_delta_decay_rate`](#setting-convars-citadel_unit_status_delta_decay_rate)
- [`ConVars/citadel_unit_status_healthbar_highlight_speed`](#setting-convars-citadel_unit_status_healthbar_highlight_speed)
- [`ConVars/citadel_unit_status_hide_names`](#setting-convars-citadel_unit_status_hide_names)
- [`ConVars/citadel_unit_status_max_distance_scale`](#setting-convars-citadel_unit_status_max_distance_scale)
- [`ConVars/citadel_unit_status_offset_player_z_offset_adjustment`](#setting-convars-citadel_unit_status_offset_player_z_offset_adjustment)
- [`ConVars/citadel_unit_status_old_update_rate`](#setting-convars-citadel_unit_status_old_update_rate)
- [`ConVars/citadel_unit_status_recent_damage_time`](#setting-convars-citadel_unit_status_recent_damage_time)
- [`ConVars/citadel_unit_status_single_bar_mode`](#setting-convars-citadel_unit_status_single_bar_mode)
- [`ConVars/citadel_unit_status_stamina_low_pips`](#setting-convars-citadel_unit_status_stamina_low_pips)
- [`ConVars/citadel_use_pvs_for_players`](#setting-convars-citadel_use_pvs_for_players)
- [`ConVars/citadel_video_preset`](#setting-convars-citadel_video_preset)
- [`ConVars/citadel_weapon_spread_debug`](#setting-convars-citadel_weapon_spread_debug)
- [`ConVars/cl_joystick_enabled`](#setting-convars-cl_joystick_enabled)
- [`ConVars/con_enable`](#setting-convars-con_enable)
- [`ConVars/default_fov`](#setting-convars-default_fov)
- [`ConVars/fps_max`](#setting-convars-fps_max)
- [`ConVars/fps_max_ui`](#setting-convars-fps_max_ui)
- [`ConVars/in_button_double_press_window`](#setting-convars-in_button_double_press_window)
- [`ConVars/mm_prefer_solo_only`](#setting-convars-mm_prefer_solo_only)
- [`ConVars/panorama_allow_transitions`](#setting-convars-panorama_allow_transitions)
- [`ConVars/panorama_classes_perf_warning_threshold_ms`](#setting-convars-panorama_classes_perf_warning_threshold_ms)
- [`ConVars/panorama_comp_layer_lru_lifetime`](#setting-convars-panorama_comp_layer_lru_lifetime)
- [`ConVars/panorama_disable_blur`](#setting-convars-panorama_disable_blur)
- [`ConVars/panorama_disable_box_shadow`](#setting-convars-panorama_disable_box_shadow)
- [`ConVars/panorama_disable_descendant_filtering`](#setting-convars-panorama_disable_descendant_filtering)
- [`ConVars/panorama_disable_draw_fancy_quad`](#setting-convars-panorama_disable_draw_fancy_quad)
- [`ConVars/panorama_disable_render_target_cache`](#setting-convars-panorama_disable_render_target_cache)
- [`ConVars/panorama_enable_secondary_layout_pass`](#setting-convars-panorama_enable_secondary_layout_pass)
- [`ConVars/panorama_joystick_enabled`](#setting-convars-panorama_joystick_enabled)
- [`ConVars/panorama_js_minidumps`](#setting-convars-panorama_js_minidumps)
- [`ConVars/panorama_max_fps`](#setting-convars-panorama_max_fps)
- [`ConVars/panorama_max_overlay_fps`](#setting-convars-panorama_max_overlay_fps)
- [`ConVars/panorama_max_text_shadow_strength`](#setting-convars-panorama_max_text_shadow_strength)
- [`ConVars/panorama_min_comp_layer_cache_cost`](#setting-convars-panorama_min_comp_layer_cache_cost)
- [`ConVars/panorama_panel_occlusion`](#setting-convars-panorama_panel_occlusion)
- [`ConVars/panorama_render_target_cache_max_size`](#setting-convars-panorama_render_target_cache_max_size)
- [`ConVars/panorama_skip_composition_layer_content_paint`](#setting-convars-panorama_skip_composition_layer_content_paint)
- [`ConVars/panorama_temp_comp_layer_min_dimension`](#setting-convars-panorama_temp_comp_layer_min_dimension)
- [`ConVars/panorama_transition_time_factor`](#setting-convars-panorama_transition_time_factor)
- [`ConVars/panorama_worldpanel_update_culling`](#setting-convars-panorama_worldpanel_update_culling)
- [`ConVars/steam_inputhandler_enabled`](#setting-convars-steam_inputhandler_enabled)
- [`ConVars/v8_maximum_heap_size_mb`](#setting-convars-v8_maximum_heap_size_mb)
- [`ConVars/viewmodel_fov`](#setting-convars-viewmodel_fov)

<a id="setting-convars-citadel_action_refresh_interval"></a>
## `ConVars/citadel_action_refresh_interval`

Undocumented client interval; default 0.1, requested 0.11. The dump supplies no help text.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0.11` (active, [L1050](../../../stable-config/gameinfo.gi#L1050)) |
| Experimental | `0.11` (active, [L1050](../../../experimental-config/gameinfo.gi#L1050)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0.11` (active, [L1225](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1225)) |

**Valve registration:** default `0.1`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Added by OptimizationLock 3.7; stable takes it with the 3.7.1 sync at the owner's request. Original individual rationale is not documented.

**Benefits and trade-offs:** A 10 percent longer interval may refresh the underlying action state slightly less often. The affected system and any CPU saving are unverified.

**Applicability and effectiveness:** Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; low for semantics and applied runtime effect. Static file, dump and upstream review only (2026-10-27 sync). No in-game test or measured FPS/latency result.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/cbb70417d7585d65097e96984e05bac52e2fae06/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/Sqooky/OptimizationLock/commit/9a44475aad3cd32e51938341253bd1375dfe29c6).

<a id="setting-convars-citadel_ai_path_pathing_time_ms_per_tick"></a>
## `ConVars/citadel_ai_path_pathing_time_ms_per_tick`

Undocumented AI pathing time per tick, by name in milliseconds, registered in the game/server module; default 0.5, requested 20.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `20` (active, [L1037](../../../stable-config/gameinfo.gi#L1037)) |
| Experimental | `20` (active, [L1037](../../../experimental-config/gameinfo.gi#L1037)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `20` (active, [L1212](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1212)) |

**Valve registration:** default `0.5`; bounds `not declared … not declared`; flags `developmentonly gamedll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Added by OptimizationLock 3.7; stable takes it with the 3.7.1 sync at the owner's request. Original individual rationale is not documented.

**Benefits and trade-offs:** The request is 40 times the registered default. If used as a budget, it may allow more pathing work on a local server. No online client effect is established.

**Applicability and effectiveness:** Registered in the game/server module; a client file is not evidence of changing an online server. Local/listen-server behavior needs checking. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; low for semantics and applied runtime effect. Static file, dump and upstream review only (2026-10-27 sync). No in-game test or measured FPS/latency result.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/cbb70417d7585d65097e96984e05bac52e2fae06/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/Sqooky/OptimizationLock/commit/9a44475aad3cd32e51938341253bd1375dfe29c6).

<a id="setting-convars-citadel_always_show_active_hud_stats"></a>
## `ConVars/citadel_always_show_active_hud_stats`

Archived client option, default false, disabled upstream. By upstream's comment, true would keep the active stats always visible.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (disabled, [L608](../../../stable-config/gameinfo.gi#L608)) |
| Experimental | `true` (disabled, [L608](../../../experimental-config/gameinfo.gi#L608)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (disabled, [L795](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L795)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `archive clientdll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** OptimizationLock 3.7 introduced this disabled example. The 3.7.1 source had a stray comment quote that the repository omitted. The current upstream example also has balanced quotes.

**Benefits and trade-offs:** None while disabled. If enabled it is a HUD readability preference, not a performance setting.

**Applicability and effectiveness:** Client registration is captured; it does not establish startup load order or effectiveness. A saved value may supersede the file. Five archive names matched saved values on one profile (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Check launch options and persistence separately. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; low for semantics and applied runtime effect. Static file, dump and upstream review only (2026-10-27 sync). No in-game test or measured FPS/latency result.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/cbb70417d7585d65097e96984e05bac52e2fae06/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/Sqooky/OptimizationLock/commit/9a44475aad3cd32e51938341253bd1375dfe29c6).

<a id="setting-convars-citadel_boss_glow_disabled"></a>
## `ConVars/citadel_boss_glow_disabled`

Name and upstream comments identify disabling boss/walker glow; Valve supplies no detailed help.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L632](../../../stable-config/gameinfo.gi#L632)) |
| Experimental | `1` (active, [L632](../../../experimental-config/gameinfo.gi#L632)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L819](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L819)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll release`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock; the owner accepts its visibility trade-offs (2026-10-15).

**Benefits and trade-offs:** May remove a readability cue if honored. No isolated performance benefit was measured.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/60).

<a id="setting-convars-citadel_bullet_shot_offset_fade_time"></a>
## `ConVars/citadel_bullet_shot_offset_fade_time`

Name suggests a fade time for bullet shot offsets; exact visual, audio, or camera consumer and units are undocumented.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L870](../../../stable-config/gameinfo.gi#L870)) |
| Experimental | `0` (active, [L870](../../../experimental-config/gameinfo.gi#L870)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1045](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1045)) |

**Valve registration:** default `0.5`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested 0 cannot be claimed to lower input latency or disable a particular effect without evidence.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_camera_dist"></a>
## `ConVars/citadel_camera_dist`

Name suggests the camera’s distance from its target; the dump supplies no detailed help, units, or special zero behavior.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (disabled, [L952](../../../stable-config/gameinfo.gi#L952)) |
| Experimental | `0` (disabled, [L952](../../../experimental-config/gameinfo.gi#L952)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (disabled, [L1127](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1127)) |

**Valve registration:** default `150`; bounds `not declared … not declared`; flags `clientdll developmentonly gamedll replicated`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Commented 0 example makes no assignment. The replicated registration does not establish local control of online camera distance.

**Applicability and effectiveness:** No renderer-specific applicability found. Replicated: server authority may replace a local request online; startup assignment does not prove online value. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_camera_height"></a>
## `ConVars/citadel_camera_height`

Vertical distance between the camera’s look-at point and its base target; engine world-unit scale is not defined by the dump.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L695](../../../stable-config/gameinfo.gi#L695)) |
| Experimental | `0` (active, [L695](../../../experimental-config/gameinfo.gi#L695)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L870](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L870)) |

**Valve registration:** default `63`; bounds `not declared … not declared`; flags `cheat clientdll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** The look at point of the camera is vertically offset by this distance.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested 0 changes camera composition if honored; it does not directly measure input responsiveness.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_camera_height_approach_speed"></a>
## `ConVars/citadel_camera_height_approach_speed`

Name suggests the speed with which camera height approaches its target; exact units and zero behavior are not documented.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (disabled, [L953](../../../stable-config/gameinfo.gi#L953)) |
| Experimental | `0` (disabled, [L953](../../../experimental-config/gameinfo.gi#L953)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (disabled, [L1128](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1128)) |

**Valve registration:** default `80`; bounds `not declared … not declared`; flags `cheat clientdll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Commented 0 example only. Upstream reports a black camera at zero, but that observation is not verified here; no responsiveness improvement is established.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_camera_height_ceiling_distance"></a>
## `ConVars/citadel_camera_height_ceiling_distance`

Absent from the pinned dump; the name suggests a ceiling-related camera distance, but current behavior is unresolved.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L696](../../../stable-config/gameinfo.gi#L696)) |
| Experimental | `0` (active, [L696](../../../experimental-config/gameinfo.gi#L696)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L871](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L871)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** No evidence establishes that requested 0 changes camera position or saves work.

**Applicability and effectiveness:** Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_camera_hero_fov"></a>
## `ConVars/citadel_camera_hero_fov`

Hero camera field of view, labelled in degrees in the settings layout. The separate custom spectator camera override has its own field of view.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `106` (disabled, [L954](../../../stable-config/gameinfo.gi#L954)) |
| Experimental | `106` (disabled, [L954](../../../experimental-config/gameinfo.gi#L954)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `106` (disabled, [L1129](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1129)) |

**Valve registration:** default `90`; bounds `75 … 90`; flags `archive clientdll per_user`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** The field of view angle of the camera when following a hero.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Outside declared bounds** 106. Rejection or clamping unverified.

**UI binding** [popup_settings.xml L1296](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/pak01_dir/panorama/layout/popups/popup_settings.xml#L1296). Check saved and live values after changing this control.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** The slider covers 75–90. The disabled 106 example exceeds that range and does not reset saved values. The owner reported a Sandbox cap of 90 in PR #83. The separate aspect ratio request targets 110 under one projection model.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. A saved value may supersede the file. Five archive names matched saved values on one profile (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Check launch options and persistence separately. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/77); [evidence 4](https://github.com/ghempy53/deadlock-config/pull/83); [evidence 5](https://github.com/ghempy53/deadlock-config/pull/84); [evidence 6](https://github.com/ghempy53/deadlock-config/pull/90); [evidence 7](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/resource/localization/citadel_main/citadel_main_english.txt#L3395).

<a id="setting-convars-citadel_camera_listening_offset"></a>
## `ConVars/citadel_camera_listening_offset`

Registered without help; the relationship between the named camera/listening offset and rendered viewpoint or audio listener is undocumented.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `-1` (disabled, [L683](../../../stable-config/gameinfo.gi#L683)); `-1` (active, [L697](../../../stable-config/gameinfo.gi#L697)) |
| Experimental | `-1` (disabled, [L683](../../../experimental-config/gameinfo.gi#L683)); `-1` (active, [L697](../../../experimental-config/gameinfo.gi#L697)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `-1` (disabled, [L858](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L858)); `-1` (active, [L872](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L872)) |

**Valve registration:** default `0`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested -1 cannot be interpreted as disable, auto, or a distance without further evidence.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Only the active occurrences request a value. The disabled examples do not cancel them. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_camera_pitch_default"></a>
## `ConVars/citadel_camera_pitch_default`

Default camera pitch. An angular unit is suggested, but the dump does not explicitly state one.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L698](../../../stable-config/gameinfo.gi#L698)) |
| Experimental | `0` (active, [L698](../../../experimental-config/gameinfo.gi#L698)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L873](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L873)) |

**Valve registration:** default `20`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** The default camera pitch.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested 0 changes initial orientation if applied; it is not a latency control.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_camera_soft_collision_angle"></a>
## `ConVars/citadel_camera_soft_collision_angle`

Sets the soft camera collision cone angle in degrees; a larger angle begins softening earlier.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `75` (active, [L684](../../../stable-config/gameinfo.gi#L684)) |
| Experimental | `75` (active, [L684](../../../experimental-config/gameinfo.gi#L684)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `75` (active, [L859](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L859)) |

**Valve registration:** default `75`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Soft camera collision cone arc angle in degrees. Larger cone angle results in earlier softening.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested 75 matches the declared default, so this is a pin rather than a documented responsiveness gain.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_camera_use_vmdl_flatten_horizontal"></a>
## `ConVars/citadel_camera_use_vmdl_flatten_horizontal`

For each camera pose set, averages X positions to reduce motion sickness, according to Valve help.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L685](../../../stable-config/gameinfo.gi#L685)) |
| Experimental | `false` (active, [L685](../../../experimental-config/gameinfo.gi#L685)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L860](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L860)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** For each camera pose set, use the average of X positions. This is a motion sickness reducing action.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited false retained with the accepted baseline. Upstream’s more-responsive-mouse explanation is speculation, not Valve’s description.

**Benefits and trade-offs:** Disabling a motion-sickness reduction may alter lateral camera motion. A measurable input-latency improvement is not established.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/59); [evidence 4](https://github.com/ghempy53/deadlock-config/pull/60).

<a id="setting-convars-citadel_camera_use_vmdl_flatten_vertical"></a>
## `ConVars/citadel_camera_use_vmdl_flatten_vertical`

Zeros the camera’s relative Z movement as a motion-sickness reduction.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L609](../../../stable-config/gameinfo.gi#L609)) |
| Experimental | `true` (active, [L609](../../../experimental-config/gameinfo.gi#L609)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L796](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L796)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Zero the relative Z axis of the camera to reduce motion sickness.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Stable took true in OptimizationLock 3.6 (PR #75); experimental kept the 3.5.3 false value until its 2026-10-27 reset to stable; both now request true. It is no longer a variant difference.

**Benefits and trade-offs:** May change hero-specific aim-down-sights vertical camera motion; no mouse-latency improvement is established.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/75).

<a id="setting-convars-citadel_camera_wobble_disable"></a>
## `ConVars/citadel_camera_wobble_disable`

Name and inherited comments identify a camera-wobble disable switch; the dump provides no details of affected events.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L686](../../../stable-config/gameinfo.gi#L686)) |
| Experimental | `true` (active, [L686](../../../experimental-config/gameinfo.gi#L686)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L861](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L861)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited true from OptimizationLock; the owner accepts the inherited camera lines (2026-10-15).

**Benefits and trade-offs:** Reduced camera motion is an intended preference. Which impacts are affected and whether the setting takes effect are unverified.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/60).

<a id="setting-convars-citadel_crosshair_hit_marker_duration"></a>
## `ConVars/citadel_crosshair_hit_marker_duration`

Name suggests duration of a crosshair hit marker; Valve provides no descriptive help or explicit units.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0.00001` (disabled, [L955](../../../stable-config/gameinfo.gi#L955)) |
| Experimental | `0.00001` (disabled, [L955](../../../experimental-config/gameinfo.gi#L955)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0.00001` (disabled, [L1130](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1130)) |

**Valve registration:** default `0.1`; bounds `not declared … not declared`; flags `archive clientdll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** The near-zero example is commented. No claim that current hit markers are removed is justified.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. A saved value may supersede the file. Five archive names matched saved values on one profile (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Check launch options and persistence separately. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_damage_indicator_height"></a>
## `ConVars/citadel_damage_indicator_height`

Name suggests height of the incoming damage-direction indicator; units are not documented.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `10` (active, [L1051](../../../stable-config/gameinfo.gi#L1051)) |
| Experimental | `10` (active, [L1051](../../../experimental-config/gameinfo.gi#L1051)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `10` (active, [L1226](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1226)) |

**Valve registration:** default `120`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested 10 versus default 120 may reduce readability if honored. The owner accepted this inherited smaller indicator; no performance gain is established.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/60).

<a id="setting-convars-citadel_damage_indicator_radius"></a>
## `ConVars/citadel_damage_indicator_radius`

Name suggests radial placement/extent of the incoming damage-direction indicator; units are not documented.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L1052](../../../stable-config/gameinfo.gi#L1052)) |
| Experimental | `1` (active, [L1052](../../../experimental-config/gameinfo.gi#L1052)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L1227](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1227)) |

**Valve registration:** default `300`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested 1 versus default 300 may change visibility or placement if honored. No performance gain is established.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_damage_indicator_width"></a>
## `ConVars/citadel_damage_indicator_width`

Name suggests width of the incoming damage-direction indicator; units are not documented.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `10` (active, [L1053](../../../stable-config/gameinfo.gi#L1053)) |
| Experimental | `10` (active, [L1053](../../../experimental-config/gameinfo.gi#L1053)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `10` (active, [L1228](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1228)) |

**Valve registration:** default `120`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested 10 versus default 120 may reduce readability if honored. No performance gain is established.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_damage_offscreen_indicator_disabled"></a>
## `ConVars/citadel_damage_offscreen_indicator_disabled`

Name suggests disabling an offscreen damage indicator; exact presentation is undocumented in the dump.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L633](../../../stable-config/gameinfo.gi#L633)) |
| Experimental | `true` (active, [L633](../../../experimental-config/gameinfo.gi#L633)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L820](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L820)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `clientdll release`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested true retains the declared default. Upstream’s trooper-portrait description is not independently verified.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_damage_report_enable"></a>
## `ConVars/citadel_damage_report_enable`

Enables the damage-report UI.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L643](../../../stable-config/gameinfo.gi#L643)) |
| Experimental | `1` (active, [L643](../../../experimental-config/gameinfo.gi#L643)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L830](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L830)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** If enabled, show damage report

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested 1 matches the declared true default; keeping the report visible is not an added performance optimization.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_damage_text_batching_window_ability"></a>
## `ConVars/citadel_damage_text_batching_window_ability`

Absent from the pinned dump. Upstream identifies it as an ability-damage batching window; current units and implementation are unresolved.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1000` (active, [L644](../../../stable-config/gameinfo.gi#L644)) |
| Experimental | `1000` (active, [L644](../../../experimental-config/gameinfo.gi#L644)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1000` (active, [L831](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L831)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** The active 1000 means it is inaccurate to say the file contains no damage-number-related assignments. The owner removed two other damage-number overrides in PR #74, not this inherited entry.

**Applicability and effectiveness:** Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/74).

<a id="setting-convars-citadel_damage_text_dynamic_emphasis"></a>
## `ConVars/citadel_damage_text_dynamic_emphasis`

Requests no dynamic emphasis on large hits. The linked threshold has default 0.25. Some CSS rules for fountain emphasis specify 150% scaling. Their selection by this ConVar is unverified.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L670](../../../stable-config/gameinfo.gi#L670)) |
| Experimental | `false` (active, [L670](../../../experimental-config/gameinfo.gi#L670)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | Not assigned |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Dynamically emphasize damage number over a certain percent of the targets max health. See citadel_damage_text_dynamic_emphasis_percent

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** On October 27 the owner requested more legible enemy health numbers and smaller damage numbers at range. PRs #95 and #96 adjusted the experimental HUD. PR #97 copied it to stable.

**Benefits and trade-offs:** Large hits may be less conspicuous. Check the same single hit above and below the threshold in Sandbox.

**Applicability and effectiveness:** Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags and declared purpose; low for applied runtime effect. Static review; the current value is untested in game in this combination.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/pak01_dir/panorama/styles/hud_event_indicator.css); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/pak01_dir/panorama/styles/hud_event_indicator.css#L1459); [evidence 4](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt#L2221); [evidence 5](https://github.com/ghempy53/deadlock-config/pull/95); [evidence 6](https://github.com/ghempy53/deadlock-config/pull/96); [evidence 7](https://github.com/ghempy53/deadlock-config/pull/97).

<a id="setting-convars-citadel_damage_text_follow_healthbar_scale"></a>
## `ConVars/citadel_damage_text_follow_healthbar_scale`

Controls whether damage text follows the victim’s health bar scale. False requests independent scaling. Resulting size needs a visual check.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L671](../../../stable-config/gameinfo.gi#L671)) |
| Experimental | `false` (active, [L671](../../../experimental-config/gameinfo.gi#L671)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | Not assigned |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Damage text follows the victim's healthbar scale

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** On October 27 the owner requested more legible enemy health numbers and smaller damage numbers at range. PRs #95 and #96 adjusted the experimental HUD. PR #97 copied it to stable.

**Benefits and trade-offs:** If honored, damage text may stay smaller at distance or grow larger close up. Compare near and far at fixed HUD scale.

**Applicability and effectiveness:** Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags and declared purpose; low for the resulting size. Current combination untested. Compare near and far targets at the same HUD scale.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/pak01_dir/panorama/styles/hud_event_indicator.css); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/95); [evidence 4](https://github.com/ghempy53/deadlock-config/pull/96); [evidence 5](https://github.com/ghempy53/deadlock-config/pull/97).

<a id="setting-convars-citadel_damage_text_height_offset_far"></a>
## `ConVars/citadel_damage_text_height_offset_far`

Offset above the target when far from the camera. The owner reduced the first request from 230 to 214 when increasing the health bar Z adjustment by 16.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `214` (active, [L665](../../../stable-config/gameinfo.gi#L665)) |
| Experimental | `214` (active, [L665](../../../experimental-config/gameinfo.gi#L665)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | Not assigned |

**Valve registration:** default `200`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** How much to offset damage numbers above when far from the camera

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** On October 27 the owner requested more legible enemy health numbers and smaller damage numbers at range. PRs #95 and #96 adjusted the experimental HUD. PR #97 copied it to stable.

**Benefits and trade-offs:** Intended to compensate for the higher bar. How this combines with health bar following remains unverified.

**Applicability and effectiveness:** Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; low for the inferred direction and applied runtime effect. The owner reported better but still small health numbers and satisfactory damage number placement after PR #95. The PR #96 combination remains unverified.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/ghempy53/deadlock-config/pull/95); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/96); [evidence 4](https://github.com/ghempy53/deadlock-config/pull/97).

<a id="setting-convars-citadel_damage_text_height_offset_near"></a>
## `ConVars/citadel_damage_text_height_offset_near`

Offset above the target when near the camera. The owner reduced the first request from 150 to 134 when increasing the health bar Z adjustment by 16.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `134` (active, [L664](../../../stable-config/gameinfo.gi#L664)) |
| Experimental | `134` (active, [L664](../../../experimental-config/gameinfo.gi#L664)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | Not assigned |

**Valve registration:** default `130`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** How much to offset damage numbers above when near from the camera

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** On October 27 the owner requested more legible enemy health numbers and smaller damage numbers at range. PRs #95 and #96 adjusted the experimental HUD. PR #97 copied it to stable.

**Benefits and trade-offs:** Intended to compensate for the higher bar. How this combines with health bar following remains unverified.

**Applicability and effectiveness:** Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; low for the inferred direction and applied runtime effect. The owner reported better but still small health numbers and satisfactory damage number placement after PR #95. The PR #96 combination remains unverified.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/ghempy53/deadlock-config/pull/95); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/96); [evidence 4](https://github.com/ghempy53/deadlock-config/pull/97).

<a id="setting-convars-citadel_damage_text_new_ability_offset_x"></a>
## `ConVars/citadel_damage_text_new_ability_offset_x`

Likely horizontal offset for ability damage numbers. The owner requested a shift to the right, implemented by adding 15 to the registered default. Direction and units are undocumented.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `35` (active, [L667](../../../stable-config/gameinfo.gi#L667)) |
| Experimental | `35` (active, [L667](../../../experimental-config/gameinfo.gi#L667)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | Not assigned |

**Valve registration:** default `20`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** On October 27 the owner requested more legible enemy health numbers and smaller damage numbers at range. PRs #95 and #96 adjusted the experimental HUD. PR #97 copied it to stable.

**Benefits and trade-offs:** Intended to move these numbers right. Direction, units and final position need a visual check.

**Applicability and effectiveness:** Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; low for the inferred direction and applied runtime effect. The owner liked the overall damage number position after PR #95. Individual offsets and the later combination were not tested separately.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/ghempy53/deadlock-config/pull/95); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/96); [evidence 4](https://github.com/ghempy53/deadlock-config/pull/97).

<a id="setting-convars-citadel_damage_text_new_bullet_offset_x"></a>
## `ConVars/citadel_damage_text_new_bullet_offset_x`

Likely horizontal offset for bullet damage numbers. The owner requested a shift to the right, implemented by adding 15 to the registered default. Direction and units are undocumented.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `45` (active, [L666](../../../stable-config/gameinfo.gi#L666)) |
| Experimental | `45` (active, [L666](../../../experimental-config/gameinfo.gi#L666)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | Not assigned |

**Valve registration:** default `30`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** On October 27 the owner requested more legible enemy health numbers and smaller damage numbers at range. PRs #95 and #96 adjusted the experimental HUD. PR #97 copied it to stable.

**Benefits and trade-offs:** Intended to move these numbers right. Direction, units and final position need a visual check.

**Applicability and effectiveness:** Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; low for the inferred direction and applied runtime effect. The owner liked the overall damage number position after PR #95. Individual offsets and the later combination were not tested separately.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/ghempy53/deadlock-config/pull/95); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/96); [evidence 4](https://github.com/ghempy53/deadlock-config/pull/97).

<a id="setting-convars-citadel_damage_text_new_melee_offset_x"></a>
## `ConVars/citadel_damage_text_new_melee_offset_x`

Likely horizontal offset for melee damage numbers. The owner requested a shift to the right, implemented by adding 15 to the registered default. Direction and units are undocumented.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `35` (active, [L668](../../../stable-config/gameinfo.gi#L668)) |
| Experimental | `35` (active, [L668](../../../experimental-config/gameinfo.gi#L668)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | Not assigned |

**Valve registration:** default `20`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** On October 27 the owner requested more legible enemy health numbers and smaller damage numbers at range. PRs #95 and #96 adjusted the experimental HUD. PR #97 copied it to stable.

**Benefits and trade-offs:** Intended to move these numbers right. Direction, units and final position need a visual check.

**Applicability and effectiveness:** Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; low for the inferred direction and applied runtime effect. The owner liked the overall damage number position after PR #95. Individual offsets and the later combination were not tested separately.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/ghempy53/deadlock-config/pull/95); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/96); [evidence 4](https://github.com/ghempy53/deadlock-config/pull/97).

<a id="setting-convars-citadel_damage_text_new_pure_offset_x"></a>
## `ConVars/citadel_damage_text_new_pure_offset_x`

Likely horizontal offset for pure damage numbers. The owner requested a shift to the right, implemented by adding 15 to the registered default. Direction and units are undocumented.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `40` (active, [L669](../../../stable-config/gameinfo.gi#L669)) |
| Experimental | `40` (active, [L669](../../../experimental-config/gameinfo.gi#L669)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | Not assigned |

**Valve registration:** default `25`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** On October 27 the owner requested more legible enemy health numbers and smaller damage numbers at range. PRs #95 and #96 adjusted the experimental HUD. PR #97 copied it to stable.

**Benefits and trade-offs:** Intended to move these numbers right. Direction, units and final position need a visual check.

**Applicability and effectiveness:** Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; low for the inferred direction and applied runtime effect. The owner liked the overall damage number position after PR #95. Individual offsets and the later combination were not tested separately.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/ghempy53/deadlock-config/pull/95); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/96); [evidence 4](https://github.com/ghempy53/deadlock-config/pull/97).

<a id="setting-convars-citadel_damage_text_show_effectiveness"></a>
## `ConVars/citadel_damage_text_show_effectiveness`

Hero Testing binds this name to Falloff Display. The tooltip describes showing falloff reduction on damage numbers.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (disabled, [L956](../../../stable-config/gameinfo.gi#L956)) |
| Experimental | `0` (disabled, [L956](../../../experimental-config/gameinfo.gi#L956)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (disabled, [L1131](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1131)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `cheat clientdll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Show the damage effectiveness on every damage number

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**UI binding** [hud_hero_testing.xml L645](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/pak01_dir/panorama/layout/hud_hero_testing.xml#L645). Check saved and live values after changing this control.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** The disabled example leaves that control alone. Scope outside testing is unknown.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/resource/localization/citadel_main/citadel_main_english.txt#L5013).

<a id="setting-convars-citadel_distance_mouse_move_for_minimap_drawing"></a>
## `ConVars/citadel_distance_mouse_move_for_minimap_drawing`

Absent from the dump; upstream labels it as the mouse movement distance between minimap drawing points.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L645](../../../stable-config/gameinfo.gi#L645)) |
| Experimental | `1` (active, [L645](../../../experimental-config/gameinfo.gi#L645)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L832](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L832)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested 1 is a preference for finer drawing in the inherited comment. Current units, effect, and processing cost are unresolved.

**Applicability and effectiveness:** Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_enable_new_ping_particle"></a>
## `ConVars/citadel_enable_new_ping_particle`

Absent from the pinned dump; the name suggests a ping-particle variant, but current registration and use are unknown.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L1054](../../../stable-config/gameinfo.gi#L1054)) |
| Experimental | `true` (active, [L1054](../../../experimental-config/gameinfo.gi#L1054)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L1229](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1229)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested true is not proof of an active effect or changed ping readability.

**Applicability and effectiveness:** Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_enable_vdata_sound_preload"></a>
## `ConVars/citadel_enable_vdata_sound_preload`

Name suggests preloading sounds referenced by Citadel vdata; detailed load behavior is not documented.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L1300](../../../stable-config/gameinfo.gi#L1300)) |
| Experimental | `true` (active, [L1300](../../../experimental-config/gameinfo.gi#L1300)) |
| Stock gameinfo override | `true` (active, [L651](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L651)) |
| OptimizationLock pinned upstream | `true` (active, [L1475](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1475)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains stock true/default true; loading time, memory, and in-match stutter effects were not measured.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-citadel_first_person"></a>
## `ConVars/citadel_first_person`

Enables a first-person viewpoint.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (disabled, [L957](../../../stable-config/gameinfo.gi#L957)) |
| Experimental | `true` (disabled, [L957](../../../experimental-config/gameinfo.gi#L957)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (disabled, [L1132](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1132)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Enables first-person viewpoint

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Commented true example only. Upstream reports character-rendering problems; these were not reproduced here.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_hideout_ball_show_juggle_count"></a>
## `ConVars/citadel_hideout_ball_show_juggle_count`

Build 6899 help describes showing the juggle count on the Hideout ball. The old name is absent from the 6905 and 6913 dumps. The new citadel_hideout_ball_juggle_minigame registration covers several related features. Replacement or aliasing remains unverified.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L646](../../../stable-config/gameinfo.gi#L646)) |
| Experimental | `1` (active, [L646](../../../experimental-config/gameinfo.gi#L646)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L833](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L833)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Check the count and effects separately in a local Hideout. The new minigame registration and ball commands do not establish an alias or online authority.

**Applicability and effectiveness:** No renderer-specific applicability found. Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for absence from the current ConVar dump. Recognition and runtime behavior remain unresolved. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt); [evidence 4](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/commands.txt#L651); [evidence 5](https://github.com/SteamTracking/GameTracking-Deadlock/blob/741383d8ab9953c63d42ebff59b51ea180805e1f/DumpSource2/convars.txt#L2983); [evidence 6](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt#L2968).

<a id="setting-convars-citadel_hideout_ball_show_juggle_fx"></a>
## `ConVars/citadel_hideout_ball_show_juggle_fx`

Build 6899 help describes effects at the apex and on landing on the Hideout ball. The old name is absent from the 6905 and 6913 dumps. The new citadel_hideout_ball_juggle_minigame registration covers several related features. Replacement or aliasing remains unverified.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L647](../../../stable-config/gameinfo.gi#L647)) |
| Experimental | `1` (active, [L647](../../../experimental-config/gameinfo.gi#L647)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L834](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L834)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Check the count and effects separately in a local Hideout. The new minigame registration and ball commands do not establish an alias or online authority.

**Applicability and effectiveness:** No renderer-specific applicability found. Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for absence from the current ConVar dump. Recognition and runtime behavior remain unresolved. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt); [evidence 4](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/commands.txt#L651); [evidence 5](https://github.com/SteamTracking/GameTracking-Deadlock/blob/741383d8ab9953c63d42ebff59b51ea180805e1f/DumpSource2/convars.txt#L2986); [evidence 6](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt#L2968).

<a id="setting-convars-citadel_hideout_enable_testing_tools"></a>
## `ConVars/citadel_hideout_enable_testing_tools`

Name suggests enabling Hideout testing tools; no explanatory help.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (disabled, [L1028](../../../stable-config/gameinfo.gi#L1028)) |
| Experimental | `true` (disabled, [L1028](../../../experimental-config/gameinfo.gi#L1028)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (disabled, [L1203](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1203)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Commented true example only. Upstream reports that it did not work; current availability is unverified.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_hud_objective_health_debug_show_midboss"></a>
## `ConVars/citadel_hud_objective_health_debug_show_midboss`

Name suggests a debug override for Midboss health visibility; the dump provides no specific behavior.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** blocked through gameinfo.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L648](../../../stable-config/gameinfo.gi#L648)) |
| Experimental | `false` (active, [L648](../../../experimental-config/gameinfo.gi#L648)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L835](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L835)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll developmentonly gameinfo_cannot_override`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock. The build 6882 dump added the override restriction after the original 6814 review.

**Benefits and trade-offs:** Requested false equals the declared default; it does not establish an always-visible Midboss bar.

**Applicability and effectiveness:** No renderer-specific applicability found. Flagged gameinfo_cannot_override: this file is not an authorized override for this ConVar. Two such lines read Valve's defaults at runtime (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/09f9017193cc65084ef86aff45b7b3458fb2db0c/DumpSource2/convars.txt#L3115).

<a id="setting-convars-citadel_hud_objective_health_enabled"></a>
## `ConVars/citadel_hud_objective_health_enabled`

Controls HUD objective health bars: 0 off; 1 shrines, Patron and Midboss; 2 T1/T2 objectives; 3 barracks, as enumerated by Valve.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `2` (active, [L649](../../../stable-config/gameinfo.gi#L649)) |
| Experimental | `2` (active, [L649](../../../experimental-config/gameinfo.gi#L649)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `2` (active, [L836](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L836)) |

**Valve registration:** default `2`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Enable/Disable HUD-level objective health bars.  0=Off. 1=Shrines, Patron, Midboss. 2=T1s and T2s. 3=Barracks

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested 2 matches the declared default. The stable inline shorthand omits Patron and Midboss from mode 1; do not use it as a full mode definition.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_hud_objective_health_idle_timeout"></a>
## `ConVars/citadel_hud_objective_health_idle_timeout`

Delay in seconds before the HUD hides objective health after damage.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (disabled, [L945](../../../stable-config/gameinfo.gi#L945)) |
| Experimental | `0` (disabled, [L945](../../../experimental-config/gameinfo.gi#L945)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (disabled, [L1120](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1120)) |

**Valve registration:** default `7`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** After how many seconds of an objective is damage to hide its health on the HUD

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** OptimizationLock 3.9 disabled the old request of 0 after reported Patron bar issues. Both configs keep it disabled.

**Benefits and trade-offs:** Registered default 7. The effective timeout and any special handling of zero need testing.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump and upstream review only (2026-11-04 sync). No in-game test or measured FPS/latency result.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/1dbf67941fff4c92881119f92b548f13c5175225/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/Sqooky/OptimizationLock/commit/7d2cb2b171c77637e4b4c7d276efc6ff9c036d4e); [evidence 4](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt#L3106).

<a id="setting-convars-citadel_hud_unit_indicators_v2_show_distance"></a>
## `ConVars/citadel_hud_unit_indicators_v2_show_distance`

Name suggests showing distance in version-2 HUD unit indicators; Valve provides no detailed help.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L1145](../../../stable-config/gameinfo.gi#L1145)) |
| Experimental | `true` (active, [L1145](../../../experimental-config/gameinfo.gi#L1145)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L1320](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1320)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `archive clientdll userinfo`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested true matches the declared default. Archived/userinfo flags mean saved values and user information participate; current display behavior is unverified.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. A saved value may supersede the file. Five archive names matched saved values on one profile (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Check launch options and persistence separately. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_in_world_item_panel_dpi"></a>
## `ConVars/citadel_in_world_item_panel_dpi`

Scales resolution of an in-world UI texture.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (disabled, [L605](../../../stable-config/gameinfo.gi#L605)) |
| Experimental | `0` (disabled, [L605](../../../experimental-config/gameinfo.gi#L605)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (disabled, [L792](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L792)) |

**Valve registration:** default `2`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** In-world texture resolution scale

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Commented 0 is unvalidated as a useful setting; no evidence establishes zero’s exact behavior or a readability/performance balance.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_melee_shake_amplitude"></a>
## `ConVars/citadel_melee_shake_amplitude`

Name suggests melee camera-shake magnitude; no descriptive help or explicit units are present.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L687](../../../stable-config/gameinfo.gi#L687)) |
| Experimental | `0` (active, [L687](../../../experimental-config/gameinfo.gi#L687)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L862](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L862)) |

**Valve registration:** default `0.55`; bounds `not declared … not declared`; flags `defensive developmentonly gamedll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Both requests are 0. The registered amplitude default is 0.55 and duration is 0.1. No evidence of control over a remote server.

**Applicability and effectiveness:** No renderer-specific applicability found. Registered in the game/server module; a client file is not evidence of changing an online server. Local/listen-server behavior needs checking. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_melee_shake_duration"></a>
## `ConVars/citadel_melee_shake_duration`

Name suggests melee camera-shake duration; no descriptive help or explicit units are present.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L688](../../../stable-config/gameinfo.gi#L688)) |
| Experimental | `0` (active, [L688](../../../experimental-config/gameinfo.gi#L688)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L863](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L863)) |

**Valve registration:** default `0.1`; bounds `not declared … not declared`; flags `defensive developmentonly gamedll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Both requests are 0. The registered amplitude default is 0.55 and duration is 0.1. No evidence of control over a remote server.

**Applicability and effectiveness:** No renderer-specific applicability found. Registered in the game/server module; a client file is not evidence of changing an online server. Local/listen-server behavior needs checking. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_minimap_overlap_scan_distance"></a>
## `ConVars/citadel_minimap_overlap_scan_distance`

Minimap overlap-scanning distance inferred from the name; Valve provides no details, units, or zero semantics.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1055](../../../stable-config/gameinfo.gi#L1055)) |
| Experimental | `0` (active, [L1055](../../../experimental-config/gameinfo.gi#L1055)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1230](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1230)) |

**Valve registration:** default `12.5`; bounds `not declared … not declared`; flags `clientdll release`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested 0 may affect overlapping markers if used. It is not proven to disable expensive scanning or preserve readability.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_minimap_trooper_size"></a>
## `ConVars/citadel_minimap_trooper_size`

Name and upstream comments identify the minimap trooper marker size; units are not documented.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `2` (active, [L650](../../../stable-config/gameinfo.gi#L650)) |
| Experimental | `2` (active, [L650](../../../experimental-config/gameinfo.gi#L650)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `2` (active, [L837](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L837)) |

**Valve registration:** default `3`; bounds `not declared … not declared`; flags `clientdll release`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Stable adopted 2 from upstream 3.6; experimental had no assignment until its 2026-10-27 reset to stable. The declared default is 3.

**Benefits and trade-offs:** Smaller markers can change readability. No CPU or GPU improvement is measured.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/75).

<a id="setting-convars-citadel_npc_force_animate_every_tick"></a>
## `ConVars/citadel_npc_force_animate_every_tick`

Name suggests forcing NPC animation each tick, but the name is absent from the pinned dump.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L1026](../../../stable-config/gameinfo.gi#L1026)) |
| Experimental | `false` (active, [L1026](../../../experimental-config/gameinfo.gi#L1026)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1201](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1201)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** The inherited active false is not evidence that current NPC animation work is reduced. Current registration or replacement is unknown.

**Applicability and effectiveness:** Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_orb_debug_draw_state"></a>
## `ConVars/citadel_orb_debug_draw_state`

Draws orb state; Valve describes the nonzero value as how long the state lingers after the orb expires.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `-1` (disabled, [L946](../../../stable-config/gameinfo.gi#L946)) |
| Experimental | `-1` (disabled, [L946](../../../experimental-config/gameinfo.gi#L946)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `-1` (disabled, [L1121](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1121)) |

**Valve registration:** default `-1`; bounds `not declared … not declared`; flags `developmentonly gamedll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Set to non-zero to draw state of orb. Value will be duration for state to linger after orb expires.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited 1 from OptimizationLock through 3.8. The owner had it disabled on 2026-11-03 after it drew red and green debug circles on soul orbs in the hideout soul-confirm practice; OptimizationLock 3.9 then disabled it too, keeping a commented -1 line whose comment says it gives a debug sphere to the soul orb in the player hideout. Both configs carry that upstream line. Upstream pulls keep it disabled.

**Benefits and trade-offs:** The former active value of 1 coincided with local debug circles. The role of debug_draw_enable and the behavior of a negative duration are unknown. The disabled example supplies no value.

**Applicability and effectiveness:** No renderer-specific applicability found. Registered in the game/server module; a client file is not evidence of changing an online server. Local/listen-server behavior needs checking. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Owner-reported 2026-11-03 (build 6842): with 1 active, debug circles followed soul orbs in the hideout soul-confirm practice and did not appear in a Street Brawl on Valve's server. With the line disabled (stable installed the same day), the owner confirmed the circles are gone.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/1dbf67941fff4c92881119f92b548f13c5175225/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/Sqooky/OptimizationLock/commit/7d2cb2b171c77637e4b4c7d276efc6ff9c036d4e); [evidence 4](https://github.com/ghempy53/deadlock-config/blob/b5d6835ce955a80ddc987b0f912949be98c6598f/docs/research/OWNER-TEST-2026-11-03.md); [evidence 5](https://github.com/ghempy53/deadlock-config/pull/103); [evidence 6](https://github.com/ghempy53/deadlock-config/pull/104).

<a id="setting-convars-citadel_per_weapon_per_surface_impact_effects"></a>
## `ConVars/citadel_per_weapon_per_surface_impact_effects`

Name suggests selecting impact effects by weapon and hit surface; Valve supplies no detailed help.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (disabled, [L607](../../../stable-config/gameinfo.gi#L607)) |
| Experimental | `false` (disabled, [L607](../../../experimental-config/gameinfo.gi#L607)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (disabled, [L794](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L794)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly gamedll replicated`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Activated through the OptimizationLock 3.5.3 sync; OptimizationLock 3.7 disabled it again, so neither config makes an assignment (experimental since its 2026-10-27 reset to stable). Upstream reports fewer impact visuals and loss of Yamato’s alternate-fire radius indicator.

**Benefits and trade-offs:** Potential ability readability loss, not simply fewer bullet tracers. Replicated state may differ online; neither the warning nor a gain is tested here.

**Applicability and effectiveness:** No renderer-specific applicability found. Replicated: server authority may replace a local request online; startup assignment does not prove online value. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/61); [evidence 4](https://github.com/Sqooky/OptimizationLock/blob/cbb70417d7585d65097e96984e05bac52e2fae06/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_perf_interval_report_s"></a>
## `ConVars/citadel_perf_interval_report_s`

Interval in seconds for writing performance statistics to the log.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `100000` (disabled, [L1027](../../../stable-config/gameinfo.gi#L1027)) |
| Experimental | `100000` (disabled, [L1027](../../../experimental-config/gameinfo.gi#L1027)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `100000` (disabled, [L1202](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1202)) |

**Valve registration:** default `60`; bounds `not declared … not declared`; flags `developmentonly gamedll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** The interval that we record performance stats to the log at measured in seconds

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Commented 100000 example only; reducing log frequency is not an established gameplay FPS optimization.

**Applicability and effectiveness:** No renderer-specific applicability found. Registered in the game/server module; a client file is not evidence of changing an online server. Local/listen-server behavior needs checking. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_player_outline_enemies"></a>
## `ConVars/citadel_player_outline_enemies`

Name suggests enemy outlines. No help text is supplied.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** blocked through gameinfo.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L1056](../../../stable-config/gameinfo.gi#L1056)) |
| Experimental | `false` (active, [L1056](../../../experimental-config/gameinfo.gi#L1056)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1231](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1231)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `clientdll developmentonly gameinfo_cannot_override`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** The false request alone cannot establish that enemy outlines are removed.

**Applicability and effectiveness:** No renderer-specific applicability found. Flagged gameinfo_cannot_override: this file is not an authorized override for this ConVar. Two such lines read Valve's defaults at runtime (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_portrait_unit_ag2_enable"></a>
## `ConVars/citadel_portrait_unit_ag2_enable`

Absent from the pinned dump; the name suggests an animation-graph path for portrait units, but exact meaning is unknown.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L1057](../../../stable-config/gameinfo.gi#L1057)) |
| Experimental | `false` (active, [L1057](../../../experimental-config/gameinfo.gi#L1057)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1232](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1232)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** No supported claim that false saves CPU or preserves portrait animation.

**Applicability and effectiveness:** Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_portrait_world_renderer_off"></a>
## `ConVars/citadel_portrait_world_renderer_off`

Name and upstream description indicate disabling the world renderer used for character portraits; no detailed help is present.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L610](../../../stable-config/gameinfo.gi#L610)) |
| Experimental | `false` (active, [L610](../../../experimental-config/gameinfo.gi#L610)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L797](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L797)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** False keeps the portrait renderer requested, consistent with the owner’s preference for shop/endgame hero models.

**Benefits and trade-offs:** It does not guarantee correctly lit portraits; rendering and lighting settings interact, and no GPU/UI cost was measured.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_roster_select_force_enable_priority_token"></a>
## `ConVars/citadel_roster_select_force_enable_priority_token`

Name suggests forcing roster-selection priority-token availability; no descriptive Valve help.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (disabled, [L958](../../../stable-config/gameinfo.gi#L958)) |
| Experimental | `true` (disabled, [L958](../../../experimental-config/gameinfo.gi#L958)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (disabled, [L1133](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1133)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Commented only. Upstream reports a crash when enabled; this audit did not test it.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_rp_show_dev_messages"></a>
## `ConVars/citadel_rp_show_dev_messages`

Name/upstream comments identify rich-presence development messages; the dump contains no explanatory help.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (disabled, [L959](../../../stable-config/gameinfo.gi#L959)) |
| Experimental | `true` (disabled, [L959](../../../experimental-config/gameinfo.gi#L959)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (disabled, [L1134](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1134)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Commented only; enabling debug spew is not a performance optimization.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_show_minimap_reveal_indicators"></a>
## `ConVars/citadel_show_minimap_reveal_indicators`

Possible control for minimap reveal indicators. Build 6899 lists a default of false without help. The name is absent from the 6905 and 6913 dumps, with no confirmed replacement.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L651](../../../stable-config/gameinfo.gi#L651)) |
| Experimental | `true` (active, [L651](../../../experimental-config/gameinfo.gi#L651)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L838](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L838)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Stable adopted true in PR #75; experimental had no assignment until its 2026-10-27 reset to stable.

**Benefits and trade-offs:** Intended HUD preference; exact conditions and readability need visual checking, not an FPS claim.

**Applicability and effectiveness:** No renderer-specific applicability found. Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/75); [evidence 4](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt); [evidence 5](https://github.com/SteamTracking/GameTracking-Deadlock/blob/741383d8ab9953c63d42ebff59b51ea180805e1f/DumpSource2/convars.txt#L4816).

<a id="setting-convars-citadel_show_old_neutral_camp_icons"></a>
## `ConVars/citadel_show_old_neutral_camp_icons`

Selects the old neutral-camp icons on the minimap.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L652](../../../stable-config/gameinfo.gi#L652)) |
| Experimental | `false` (active, [L652](../../../experimental-config/gameinfo.gi#L652)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L839](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L839)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Show the old neutral camp icons on the minimap

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Stable adopted false in PR #75; experimental had no assignment until its 2026-10-27 reset to stable.

**Benefits and trade-offs:** Changes which icon presentation is requested, with no measured performance consequence.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/75).

<a id="setting-convars-citadel_show_survey"></a>
## `ConVars/citadel_show_survey`

Forces the survey UI to be available outside matchmaking.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L871](../../../stable-config/gameinfo.gi#L871)) |
| Experimental | `true` (active, [L871](../../../experimental-config/gameinfo.gi#L871)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L1046](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1046)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** A way to force the survey UI on even outside of matchmaking

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested true is a UI test switch, not an established performance improvement.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_stuck_camera_trace_extra_length"></a>
## `ConVars/citadel_stuck_camera_trace_extra_length`

Name suggests extra trace length for camera-stuck handling; Valve supplies no detailed help.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L699](../../../stable-config/gameinfo.gi#L699)) |
| Experimental | `0` (active, [L699](../../../experimental-config/gameinfo.gi#L699)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L874](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L874)) |

**Valve registration:** default `100`; bounds `not declared … not declared`; flags `cheat clientdll gamedll replicated`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested 0 could affect collision recovery if honored. It is replicated and cheat flagged; no responsiveness benefit is established.

**Applicability and effectiveness:** No renderer-specific applicability found. Replicated: server authority may replace a local request online; startup assignment does not prove online value. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_test_ranked_summary"></a>
## `ConVars/citadel_test_ranked_summary`

Absent from the pinned dump; the name suggests a ranked-summary test UI, but current use is unresolved.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L872](../../../stable-config/gameinfo.gi#L872)) |
| Experimental | `true` (active, [L872](../../../experimental-config/gameinfo.gi#L872)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L1047](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1047)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** No evidence that true improves performance or has a useful gameplay effect.

**Applicability and effectiveness:** Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_tightcamera_alternative"></a>
## `ConVars/citadel_tightcamera_alternative`

An alternative value for a tight-camera test mode; the dump does not document the mode or units.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L700](../../../stable-config/gameinfo.gi#L700)) |
| Experimental | `1` (active, [L700](../../../experimental-config/gameinfo.gi#L700)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L875](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L875)) |

**Valve registration:** default `1.3`; bounds `not declared … not declared`; flags `archive clientdll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Tight-camera test mode alternative.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested 1 is an inherited test setting; it is not demonstrated to improve gameplay responsiveness.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. A saved value may supersede the file. Five archive names matched saved values on one profile (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Check launch options and persistence separately. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_trooper_glow_disabled"></a>
## `ConVars/citadel_trooper_glow_disabled`

Name and upstream comments identify disabling trooper glow; Valve supplies no detailed help.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L611](../../../stable-config/gameinfo.gi#L611)) |
| Experimental | `true` (active, [L611](../../../experimental-config/gameinfo.gi#L611)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L798](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L798)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll release`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock; the owner accepts its visibility trade-offs (2026-10-15).

**Benefits and trade-offs:** May remove a readability cue if honored. No isolated performance benefit was measured.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Owner probe on 2026-11-03, build 6842. Local Hideout read true, matching the request after normalization. No current or online readback.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/60); [evidence 4](https://github.com/ghempy53/deadlock-config/blob/aa3f4610b1dd6c04bc5c1c81859fc36ff0350cac/docs/research/OWNER-PROBE-2026-11-03.md).

<a id="setting-convars-citadel_unit_status_allies_see_thru_walls"></a>
## `ConVars/citadel_unit_status_allies_see_thru_walls`

Name and upstream comment indicate showing ally unit-status information through walls; detailed conditions are undocumented.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L634](../../../stable-config/gameinfo.gi#L634)) |
| Experimental | `true` (active, [L634](../../../experimental-config/gameinfo.gi#L634)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L821](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L821)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested true matches the declared default. It should not be conflated with an enemy-outline or entire-player-rendering control.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_unit_status_delta_decay_delay"></a>
## `ConVars/citadel_unit_status_delta_decay_delay`

Name/upstream comment indicate delay before the damage-delta bar begins decaying; Valve provides no detailed help or explicit units.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (disabled, [L627](../../../stable-config/gameinfo.gi#L627)) |
| Experimental | `0` (disabled, [L627](../../../experimental-config/gameinfo.gi#L627)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (disabled, [L814](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L814)) |

**Valve registration:** default `0.3`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Commented only; declared default is 0.3, not the 0.5 in stable. No current HUD change is established.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_unit_status_delta_decay_rate"></a>
## `ConVars/citadel_unit_status_delta_decay_rate`

Name/upstream comment indicate damage-delta bar decay speed; detailed scaling is undocumented.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `10` (disabled, [L628](../../../stable-config/gameinfo.gi#L628)) |
| Experimental | `10` (disabled, [L628](../../../experimental-config/gameinfo.gi#L628)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `10` (disabled, [L815](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L815)) |

**Valve registration:** default `3`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Commented only; declared default is 3, not the 0.5 in stable. No current HUD change is established.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_unit_status_healthbar_highlight_speed"></a>
## `ConVars/citadel_unit_status_healthbar_highlight_speed`

Name and owner report identify health-bar highlight/fill animation speed; Valve supplies no detailed help, range, or units.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `999` (active, [L725](../../../stable-config/gameinfo.gi#L725)) |
| Experimental | `999` (active, [L725](../../../experimental-config/gameinfo.gi#L725)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `999` (active, [L900](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L900)) |

**Valve registration:** default `2`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Upstream 999, requested by both configs since 2026-10-27 (stable since PR #75).

**Benefits and trade-offs:** A faster visual highlight may be easier to read but cannot make authoritative health updates arrive sooner. Exact interpolation and online display behavior are unmeasured.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. The owner reported that a lower setting (100) removed slow refill highlighting; 999 has no isolated in-game confirmation.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/59); [evidence 4](https://github.com/ghempy53/deadlock-config/pull/75).

<a id="setting-convars-citadel_unit_status_hide_names"></a>
## `ConVars/citadel_unit_status_hide_names`

Upstream comment: hides player names from health bars. Registered default false; requested true.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L659](../../../stable-config/gameinfo.gi#L659)) |
| Experimental | `true` (active, [L659](../../../experimental-config/gameinfo.gi#L659)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L846](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L846)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `cheat clientdll release`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Added by OptimizationLock 3.7; stable takes it with the 3.7.1 sync at the owner's request. Original individual rationale is not documented.

**Benefits and trade-offs:** If honored, hero names no longer appear over health bars, reducing at-a-glance target identification. No performance gain is measured.

**Applicability and effectiveness:** The menu binds the separate citadel_unit_status_hero_name_mode (2 for None). Interaction with this request is unverified. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; low for semantics and applied runtime effect. Static file, dump and upstream review only (2026-10-27 sync). No in-game test or measured FPS/latency result.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/cbb70417d7585d65097e96984e05bac52e2fae06/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/Sqooky/OptimizationLock/commit/9a44475aad3cd32e51938341253bd1375dfe29c6); [evidence 4](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/pak01_dir/panorama/layout/popups/popup_settings.xml#L1190).

<a id="setting-convars-citadel_unit_status_max_distance_scale"></a>
## `ConVars/citadel_unit_status_max_distance_scale`

Likely a distance scale for the health overlay. The base health value label uses 18px in unit_status_v2.css. How the engine scales the label with the overlay remains open.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1.3` (active, [L662](../../../stable-config/gameinfo.gi#L662)) |
| Experimental | `1.3` (active, [L662](../../../experimental-config/gameinfo.gi#L662)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | Not assigned |

**Valve registration:** default `1`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** On October 27 the owner requested more legible enemy health numbers and smaller damage numbers at range. PRs #95 and #96 adjusted the experimental HUD. PR #97 copied it to stable.

**Benefits and trade-offs:** The intended larger overlay may cover more of the target. Check close and distant bots with the same HUD settings.

**Applicability and effectiveness:** Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; low for the inferred direction and applied runtime effect. The owner reported better but still small health numbers and satisfactory damage number placement after PR #95. The PR #96 combination remains unverified.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/pak01_dir/panorama/styles/unit_status_v2.css); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/pak01_dir/panorama/styles/unit_status_v2.css#L1340); [evidence 4](https://github.com/ghempy53/deadlock-config/pull/95); [evidence 5](https://github.com/ghempy53/deadlock-config/pull/96); [evidence 6](https://github.com/ghempy53/deadlock-config/pull/97).

<a id="setting-convars-citadel_unit_status_offset_player_z_offset_adjustment"></a>
## `ConVars/citadel_unit_status_offset_player_z_offset_adjustment`

Character Z adjustment independent of model offset. The owner raised the request from 32 to 48 to move the health bar and number up.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `48` (active, [L663](../../../stable-config/gameinfo.gi#L663)) |
| Experimental | `48` (active, [L663](../../../experimental-config/gameinfo.gi#L663)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | Not assigned |

**Valve registration:** default `16`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Z Offset for all charcters, indpendent of the vmdl offset.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** On October 27 the owner requested more legible enemy health numbers and smaller damage numbers at range. PRs #95 and #96 adjusted the experimental HUD. PR #97 copied it to stable.

**Benefits and trade-offs:** If honored, more separation can improve readability or obscure a different target. Damage number interaction remains untested.

**Applicability and effectiveness:** Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; low for the inferred direction and applied runtime effect. The owner reported better but still small health numbers and satisfactory damage number placement after PR #95. The PR #96 combination remains unverified.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/ghempy53/deadlock-config/pull/95); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/96); [evidence 4](https://github.com/ghempy53/deadlock-config/pull/97).

<a id="setting-convars-citadel_unit_status_old_update_rate"></a>
## `ConVars/citadel_unit_status_old_update_rate`

Historical health-bar/UI setting absent from the pinned dump. The original comment indicates intent, but current registration and implementation remain unresolved.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `15` (active, [L653](../../../stable-config/gameinfo.gi#L653)) |
| Experimental | `15` (active, [L653](../../../experimental-config/gameinfo.gi#L653)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `15` (active, [L840](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L840)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Do not assert current HUD refresh, layout, distance, or stamina behavior from this old name. Stable removed the dpi and ally-distance entries in PR #75; experimental dropped them with its 2026-10-27 reset to stable.

**Applicability and effectiveness:** Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/75).

<a id="setting-convars-citadel_unit_status_recent_damage_time"></a>
## `ConVars/citadel_unit_status_recent_damage_time`

Name suggests how long recent damage affects health-bar display; upstream links it to a numerical-health display, but Valve provides no help.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `inf` (disabled, [L629](../../../stable-config/gameinfo.gi#L629)) |
| Experimental | `inf` (disabled, [L629](../../../experimental-config/gameinfo.gi#L629)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `inf` (disabled, [L816](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L816)) |

**Valve registration:** default `0.25`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Commented inf example is not a validated special value. Upstream reports persistent jitter with it; no test reproduced that here.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_unit_status_single_bar_mode"></a>
## `ConVars/citadel_unit_status_single_bar_mode`

Historical health-bar/UI setting absent from the pinned dump. The original comment indicates intent, but current registration and implementation remain unresolved.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L654](../../../stable-config/gameinfo.gi#L654)) |
| Experimental | `false` (active, [L654](../../../experimental-config/gameinfo.gi#L654)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L841](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L841)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Do not assert current HUD refresh, layout, distance, or stamina behavior from this old name. Stable removed the dpi and ally-distance entries in PR #75; experimental dropped them with its 2026-10-27 reset to stable.

**Applicability and effectiveness:** Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/75).

<a id="setting-convars-citadel_unit_status_stamina_low_pips"></a>
## `ConVars/citadel_unit_status_stamina_low_pips`

Historical health-bar/UI setting absent from the pinned dump. The original comment indicates intent, but current registration and implementation remain unresolved.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `7` (active, [L655](../../../stable-config/gameinfo.gi#L655)) |
| Experimental | `7` (active, [L655](../../../experimental-config/gameinfo.gi#L655)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `7` (active, [L842](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L842)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Do not assert current HUD refresh, layout, distance, or stamina behavior from this old name. Stable removed the dpi and ally-distance entries in PR #75; experimental dropped them with its 2026-10-27 reset to stable.

**Applicability and effectiveness:** Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/75).

<a id="setting-convars-citadel_use_pvs_for_players"></a>
## `ConVars/citadel_use_pvs_for_players`

Name suggests using potentially visible sets for players. OptimizationLock 4.0's comment says true culls players at certain distances, which can get in the way of very long-range shots; that is upstream's description, not a verified mechanism.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L620](../../../stable-config/gameinfo.gi#L620)) |
| Experimental | `false` (active, [L620](../../../experimental-config/gameinfo.gi#L620)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L807](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L807)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `developmentonly gamedll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited true from OptimizationLock through 3.9. OptimizationLock 4.0 (21fcc62, on main 48f2ed1) moved the line into the user-facing preferences block and set it to false, which is Valve's registered default, because of the long-range culling it describes; both configs take false. The 4.0 comment was internally inconsistent about which value it recommends; 4.1 (ff494a9) rewords it to suggest true only for players who do not need very long-range shots. Its value, false, is what is adopted.

**Benefits and trade-offs:** The request matches the registered default. Local server use and visibility at range remain uncertain. There is no evidence of configuring a remote server or cutting client costs.

**Applicability and effectiveness:** No renderer-specific applicability found. Registered in the game/server module; a client file is not evidence of changing an online server. Local/listen-server behavior needs checking. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Compare the same long sight line on a local server and online. No current visibility test.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/48f2ed1f4c2235bdcde665f3ae0c47c62b904eca/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/Sqooky/OptimizationLock/commit/21fcc624b6de605493f804cdd08eee2960428c72); [evidence 4](https://github.com/Sqooky/OptimizationLock/blob/895b7d43ff35ce7dd7f1eeb900fd0fb20988a755/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_video_preset"></a>
## `ConVars/citadel_video_preset`

Selects the rendering performance level; the dump declares a range of 0–3.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `9` (active, [L850](../../../stable-config/gameinfo.gi#L850)) |
| Experimental | `9` (active, [L850](../../../experimental-config/gameinfo.gi#L850)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `9` (active, [L1025](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1025)) |

**Valve registration:** default `3`; bounds `0 … 3`; flags `archive clientdll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Rendering performance level.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Outside declared bounds** 9. Rejection or clamping unverified.

**UI binding** [popup_settings.xml L906](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/pak01_dir/panorama/layout/popups/popup_settings.xml#L906). Check saved and live values after changing this control.

**Why retained / provenance:** Inherited from OptimizationLock. The reason for requesting 9 is undocumented and no owner test establishes acceptance.

**Benefits and trade-offs:** The inherited request 9 lies outside the declared range and is not a documented preset. The snapshot does not establish whether startup rejects, clamps or otherwise transforms it; saved/menu settings can also participate. Do not describe 9 as an effective special performance mode.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. A saved value may supersede the file. Five archive names matched saved values on one profile (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Check launch options and persistence separately. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-citadel_weapon_spread_debug"></a>
## `ConVars/citadel_weapon_spread_debug`

Weapon-spread debug setting inferred from the name; the dump has no detailed help.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (disabled, [L960](../../../stable-config/gameinfo.gi#L960)) |
| Experimental | `true` (disabled, [L960](../../../experimental-config/gameinfo.gi#L960)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (disabled, [L1135](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1135)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** The unquoted true example is commented and must still be inventoried. No runtime effect from the comment is claimed.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-cl_joystick_enabled"></a>
## `ConVars/cl_joystick_enabled`

Enables game joystick input.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1289](../../../stable-config/gameinfo.gi#L1289)) |
| Experimental | `0` (active, [L1289](../../../experimental-config/gameinfo.gi#L1289)) |
| Stock gameinfo override | `0` (active, [L640](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L640)) |
| OptimizationLock pinned upstream | `0` (active, [L1464](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1464)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `archive`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Enable joystick input

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains Valve stock 0 and aligns with the owner’s Steam Input preference.

**Benefits and trade-offs:** Game joystick input and Steam Input are separate settings; neither alone proves all controller input routes are disabled.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. A saved value may supersede the file. Five archive names matched saved values on one profile (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Check launch options and persistence separately. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-con_enable"></a>
## `ConVars/con_enable`

Allows activation of the developer console.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L1146](../../../stable-config/gameinfo.gi#L1146)) |
| Experimental | `true` (active, [L1146](../../../experimental-config/gameinfo.gi#L1146)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L1321](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1321)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `archive per_user`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Allows the console to be activated.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested true enables a control/diagnostic surface, with no established gameplay-performance benefit.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. A saved value may supersede the file. Five archive names matched saved values on one profile (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Check launch options and persistence separately. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-default_fov"></a>
## `ConVars/default_fov`

Camera/viewmodel angle control suggested by the name, with no explanatory help in the dump.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L883](../../../stable-config/gameinfo.gi#L883)) |
| Experimental | `0` (active, [L883](../../../experimental-config/gameinfo.gi#L883)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1058](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1058)) |

**Valve registration:** default `70`; bounds `not declared … not declared`; flags `cheat clientdll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** The requested value should not be interpreted as disabling the camera, enabling automatic FOV, or improving latency. Relevance to Deadlock’s hero camera is unverified.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-fps_max"></a>
## `ConVars/fps_max`

Frame-rate limit; Valve explicitly documents 0 as unlimited and says it does not apply to dedicated servers.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1264](../../../stable-config/gameinfo.gi#L1264)) |
| Experimental | `0` (active, [L1264](../../../experimental-config/gameinfo.gi#L1264)) |
| Stock gameinfo override | `400` (active, [L615](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L615)) |
| OptimizationLock pinned upstream | `400` (active, [L1439](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1439)) |

**Valve registration:** default `120`; bounds `not declared … not declared`; flags `archive release`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Frame rate limiter.  0=no limit.  Does not apply to dedicated server.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**UI binding** [popup_settings.xml L1011](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/pak01_dir/panorama/layout/popups/popup_settings.xml#L1011). Check saved and live values after changing this control.

**Why retained / provenance:** Explicit owner preference for uncapped game FPS. Requested 0 differs from Valve stock gameinfo 400 and declared default 120.

**Benefits and trade-offs:** Allows higher render throughput when resources permit; no measured improvement is claimed and no alternate cap is proposed.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. A saved value may supersede the file. Five archive names matched saved values on one profile (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Check launch options and persistence separately. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Owner Hideout probe on 2026-11-03, build 6842. Live value matched saved 1000, different from the file request. With the launch options added, the live value and subsequent save were both 0. Current precedence untested.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi); [evidence 4](https://github.com/ghempy53/deadlock-config/pull/60); [evidence 5](https://github.com/ghempy53/deadlock-config/pull/73); [evidence 6](https://github.com/ghempy53/deadlock-config/pull/79); [evidence 7](https://github.com/ghempy53/deadlock-config/blob/aa3f4610b1dd6c04bc5c1c81859fc36ff0350cac/docs/research/OWNER-PROBE-2026-11-03.md).

<a id="setting-convars-fps_max_ui"></a>
## `ConVars/fps_max_ui`

Frame-rate limit while game UI is displayed; 0 means unlimited and does not apply to dedicated servers.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1265](../../../stable-config/gameinfo.gi#L1265)) |
| Experimental | `0` (active, [L1265](../../../experimental-config/gameinfo.gi#L1265)) |
| Stock gameinfo override | `120` (active, [L616](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L616)) |
| OptimizationLock pinned upstream | `120` (active, [L1440](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1440)) |

**Valve registration:** default `0`; bounds `not declared … not declared`; flags `archive`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Frame rate limiter while the game UI is displayed.  0=no limit.  Does not apply to dedicated server.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**UI binding** [popup_settings.xml L1048](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/pak01_dir/panorama/layout/popups/popup_settings.xml#L1048). Check saved and live values after changing this control.

**Why retained / provenance:** Explicit owner preference for uncapped UI/game FPS. Requested 0 equals the declared default but differs from stock gameinfo 120.

**Benefits and trade-offs:** Potentially more rendering work in UI than with Valve’s stock limit; no measured effect here.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. A saved value may supersede the file. Five archive names matched saved values on one profile (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Check launch options and persistence separately. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Owner Hideout probe on 2026-11-03, build 6842. Live value matched saved 1000, different from the file request. With the launch options added, the live value and subsequent save were both 0. Current precedence untested.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi); [evidence 4](https://github.com/ghempy53/deadlock-config/pull/60); [evidence 5](https://github.com/ghempy53/deadlock-config/pull/73); [evidence 6](https://github.com/ghempy53/deadlock-config/pull/79); [evidence 7](https://github.com/ghempy53/deadlock-config/blob/aa3f4610b1dd6c04bc5c1c81859fc36ff0350cac/docs/research/OWNER-PROBE-2026-11-03.md).

<a id="setting-convars-in_button_double_press_window"></a>
## `ConVars/in_button_double_press_window`

Sets the maximum interval between presses treated as a double press; seconds are suggested by the values but not explicitly stated in help.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0.3` (active, [L1267](../../../stable-config/gameinfo.gi#L1267)) |
| Experimental | `0.3` (active, [L1267](../../../experimental-config/gameinfo.gi#L1267)) |
| Stock gameinfo override | `0.3` (active, [L618](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L618)) |
| OptimizationLock pinned upstream | `0.3` (active, [L1442](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1442)) |

**Valve registration:** default `0.22`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly gamedll replicated`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** How short the time between presses needs to be for us to consider it a double-press

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Stock requests 0.3. A wider double-press window could change which presses count as a pair. No change in input latency was measured.

**Applicability and effectiveness:** No renderer-specific applicability found. Replicated: server authority may replace a local request online; startup assignment does not prove online value. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-mm_prefer_solo_only"></a>
## `ConVars/mm_prefer_solo_only`

Requests preference for matching with other solo players when not in a party.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (disabled, [L606](../../../stable-config/gameinfo.gi#L606)) |
| Experimental | `true` (disabled, [L606](../../../experimental-config/gameinfo.gi#L606)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (disabled, [L793](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L793)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `archive clientdll release`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Prefer being matched with other solo players when not in a party

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Commented only. It concerns matchmaking preference, not rendering performance; upstream’s subjective matchmaking experience is not an FPS result.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. A saved value may supersede the file. Five archive names matched saved values on one profile (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Check launch options and persistence separately. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-panorama_allow_transitions"></a>
## `ConVars/panorama_allow_transitions`

Name suggests allowing UI transitions; Valve supplies no detailed help, so exact consumers and behavior remain undocumented.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L727](../../../stable-config/gameinfo.gi#L727)) |
| Experimental | `false` (active, [L727](../../../experimental-config/gameinfo.gi#L727)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L902](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L902)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly hidden`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Changing UI composition can affect appearance or stale/missing information. Upstream visual observations are not reproduced, and no measured savings are established.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-panorama_classes_perf_warning_threshold_ms"></a>
## `ConVars/panorama_classes_perf_warning_threshold_ms`

Absent from the dump but present in Valve stock gameinfo; the stock comment says it sets a threshold for warnings when classes change at the hierarchy root.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0.75` (active, [L1197](../../../stable-config/gameinfo.gi#L1197)) |
| Experimental | `0.75` (active, [L1197](../../../experimental-config/gameinfo.gi#L1197)) |
| Stock gameinfo override | `0.75` (active, [L548](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L548)) |
| OptimizationLock pinned upstream | `0.75` (active, [L1372](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1372)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** This is a direct counterexample to treating dump absence as proof of removal. The 0.75 threshold is labelled milliseconds; runtime registration remains unverified.

**Applicability and effectiveness:** Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-panorama_comp_layer_lru_lifetime"></a>
## `ConVars/panorama_comp_layer_lru_lifetime`

Name suggests the lifetime of least-recently-used UI composition layers; units and eviction details are not documented.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `4` (active, [L657](../../../stable-config/gameinfo.gi#L657)) |
| Experimental | `4` (active, [L657](../../../experimental-config/gameinfo.gi#L657)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `4` (active, [L844](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L844)) |

**Valve registration:** default `1`; bounds `not declared … not declared`; flags `defensive developmentonly hidden`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested 4 may retain layers longer if that interpretation is correct. Cache memory and hit-rate benefit are unverified, not a promised stutter fix.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-panorama_disable_blur"></a>
## `ConVars/panorama_disable_blur`

Name suggests disabling UI blur; Valve supplies no detailed help, so exact consumers and behavior remain undocumented.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L728](../../../stable-config/gameinfo.gi#L728)) |
| Experimental | `true` (active, [L728](../../../experimental-config/gameinfo.gi#L728)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L903](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L903)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `defensive developmentonly hidden`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Changing UI composition can affect appearance or stale/missing information. Upstream visual observations are not reproduced, and no measured savings are established.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-panorama_disable_box_shadow"></a>
## `ConVars/panorama_disable_box_shadow`

Name suggests disabling UI box shadows; Valve supplies no detailed help, so exact consumers and behavior remain undocumented.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (disabled, [L724](../../../stable-config/gameinfo.gi#L724)) |
| Experimental | `true` (disabled, [L724](../../../experimental-config/gameinfo.gi#L724)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (disabled, [L899](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L899)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `defensive developmentonly hidden`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Changing UI composition can affect appearance or stale/missing information. Upstream visual observations are not reproduced, and no measured savings are established.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-panorama_disable_descendant_filtering"></a>
## `ConVars/panorama_disable_descendant_filtering`

Disables filtering of descendant selectors in Panorama.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (disabled, [L970](../../../stable-config/gameinfo.gi#L970)) |
| Experimental | `true` (disabled, [L970](../../../experimental-config/gameinfo.gi#L970)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (disabled, [L1145](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1145)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `defensive developmentonly hidden`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Disable descendant selector filtering

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Commented true example only. Upstream reports HUD problems, which this audit did not reproduce; it is not an optimization recommendation.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-panorama_disable_draw_fancy_quad"></a>
## `ConVars/panorama_disable_draw_fancy_quad`

Name suggests disabling a UI quad drawing path; Valve supplies no detailed help, so exact consumers and behavior remain undocumented.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (disabled, [L971](../../../stable-config/gameinfo.gi#L971)) |
| Experimental | `true` (disabled, [L971](../../../experimental-config/gameinfo.gi#L971)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (disabled, [L1146](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1146)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `defensive developmentonly hidden`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Changing UI composition can affect appearance or stale/missing information. Upstream visual observations are not reproduced, and no measured savings are established.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-panorama_disable_render_target_cache"></a>
## `ConVars/panorama_disable_render_target_cache`

Name suggests disabling the UI render-target cache; Valve’s stock comment explicitly says 0 enables its cache optimization.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1202](../../../stable-config/gameinfo.gi#L1202)) |
| Experimental | `0` (active, [L1202](../../../experimental-config/gameinfo.gi#L1202)) |
| Stock gameinfo override | `0` (active, [L553](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L553)) |
| OptimizationLock pinned upstream | `0` (active, [L1377](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1377)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly hidden`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retained stock optimization, not evidence of a repository-specific gain.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-panorama_enable_secondary_layout_pass"></a>
## `ConVars/panorama_enable_secondary_layout_pass`

Name suggests a secondary UI layout pass; Valve supplies no detailed help, so exact consumers and behavior remain undocumented.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (disabled, [L972](../../../stable-config/gameinfo.gi#L972)) |
| Experimental | `false` (disabled, [L972](../../../experimental-config/gameinfo.gi#L972)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (disabled, [L1147](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1147)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly hidden`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Changing UI composition can affect appearance or stale/missing information. Upstream visual observations are not reproduced, and no measured savings are established.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-panorama_joystick_enabled"></a>
## `ConVars/panorama_joystick_enabled`

Enables joystick input to the Panorama UI.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1290](../../../stable-config/gameinfo.gi#L1290)) |
| Experimental | `0` (active, [L1290](../../../experimental-config/gameinfo.gi#L1290)) |
| Stock gameinfo override | `0` (active, [L641](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L641)) |
| OptimizationLock pinned upstream | `0` (active, [L1465](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1465)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `archive`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Enable panorama joystick input

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Valve stock disables this input path; it is not a measured UI CPU optimization.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. A saved value may supersede the file. Five archive names matched saved values on one profile (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Check launch options and persistence separately. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-panorama_js_minidumps"></a>
## `ConVars/panorama_js_minidumps`

Enables sending minidumps for JavaScript exceptions, per console help.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L1200](../../../stable-config/gameinfo.gi#L1200)) |
| Experimental | `1` (active, [L1200](../../../experimental-config/gameinfo.gi#L1200)) |
| Stock gameinfo override | `1` (active, [L551](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L551)) |
| OptimizationLock pinned upstream | `1` (active, [L1375](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1375)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `defensive developmentonly hidden`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Enable sending minidumps on JS Exceptions.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retained stock 1 supports diagnosis; it is not a performance reduction. The inspected sources do not establish dump contents or transport details.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-panorama_max_fps"></a>
## `ConVars/panorama_max_fps`

Absent from the pinned dump; inherited comments call this a UI/overlay frame cap, but current registration and effect are unknown.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `30` (active, [L679](../../../stable-config/gameinfo.gi#L679)) |
| Experimental | `30` (active, [L679](../../../experimental-config/gameinfo.gi#L679)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `30` (active, [L854](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L854)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** The old requested 30 must not be described as an effective cap or reconciled by silently changing it. Verify runtime registration first.

**Applicability and effectiveness:** Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-panorama_max_overlay_fps"></a>
## `ConVars/panorama_max_overlay_fps`

Absent from the pinned dump; inherited comments call this a UI/overlay frame cap, but current registration and effect are unknown.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `30` (active, [L680](../../../stable-config/gameinfo.gi#L680)) |
| Experimental | `30` (active, [L680](../../../experimental-config/gameinfo.gi#L680)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `30` (active, [L855](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L855)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** The old requested 30 must not be described as an effective cap or reconciled by silently changing it. Verify runtime registration first.

**Applicability and effectiveness:** Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-panorama_max_text_shadow_strength"></a>
## `ConVars/panorama_max_text_shadow_strength`

Name suggests maximum UI text-shadow strength; Valve supplies no detailed help, so exact consumers and behavior remain undocumented.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `10` (disabled, [L973](../../../stable-config/gameinfo.gi#L973)) |
| Experimental | `10` (disabled, [L973](../../../experimental-config/gameinfo.gi#L973)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `10` (disabled, [L1148](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1148)) |

**Valve registration:** default `10`; bounds `not declared … not declared`; flags `defensive developmentonly hidden`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Changing UI composition can affect appearance or stale/missing information. Upstream visual observations are not reproduced, and no measured savings are established.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-panorama_min_comp_layer_cache_cost"></a>
## `ConVars/panorama_min_comp_layer_cache_cost`

Apparent minimum cost for caching a Panorama composition layer. The dump gives no cost units or guarantee that zero caches every layer.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L642](../../../stable-config/gameinfo.gi#L642)) |
| Experimental | `0` (active, [L642](../../../experimental-config/gameinfo.gi#L642)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L829](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L829)) |

**Valve registration:** default `4096`; bounds `not declared … not declared`; flags `defensive developmentonly hidden`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Added by OptimizationLock 3.8; both configs take it with the 3.8 sync at the owner's request (stable first, experimental the same day).

**Benefits and trade-offs:** Upstream reports roughly 300 MB more VRAM. More caching could reduce HUD repaint work, or add memory pressure; neither is measured here.

**Applicability and effectiveness:** No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; low for declared purpose and applied runtime effect. Static file, dump and upstream review only (2026-11-02 sync). No in-game test or measured FPS/latency result.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/69a665c27524040072e66f7b7b4afdc57c6b320e/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/Sqooky/OptimizationLock/commit/01992b4ddd1b0dd2ff493770da2246f1e46dac05).

<a id="setting-convars-panorama_panel_occlusion"></a>
## `ConVars/panorama_panel_occlusion`

Name suggests UI panel occlusion; Valve supplies no detailed help, so exact consumers and behavior remain undocumented.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L729](../../../stable-config/gameinfo.gi#L729)) |
| Experimental | `true` (active, [L729](../../../experimental-config/gameinfo.gi#L729)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L904](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L904)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly hidden`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Changing UI composition can affect appearance or stale/missing information. Upstream visual observations are not reproduced, and no measured savings are established.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-panorama_render_target_cache_max_size"></a>
## `ConVars/panorama_render_target_cache_max_size`

Name suggests a maximum size for the UI render-target cache, but the dump does not state units or allocation semantics.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `134217728` (disabled, [L641](../../../stable-config/gameinfo.gi#L641)) |
| Experimental | `134217728` (disabled, [L641](../../../experimental-config/gameinfo.gi#L641)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `134217728` (disabled, [L828](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L828)) |

**Valve registration:** default `31457280`; bounds `not declared … not declared`; flags `defensive developmentonly hidden`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Commented 134217728 is about 4.27 times the declared 31457280, not exactly four times. It is not an active memory allocation or an established performance recommendation.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-panorama_skip_composition_layer_content_paint"></a>
## `ConVars/panorama_skip_composition_layer_content_paint`

Name and Valve stock comments identify a UI composition-layer optimization; exact skip conditions are not documented.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L1205](../../../stable-config/gameinfo.gi#L1205)) |
| Experimental | `1` (active, [L1205](../../../experimental-config/gameinfo.gi#L1205)) |
| Stock gameinfo override | `1` (active, [L556](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L556)) |
| OptimizationLock pinned upstream | `1` (active, [L1380](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1380)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly hidden`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retained stock true; no extra gain over stock is established.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-panorama_temp_comp_layer_min_dimension"></a>
## `ConVars/panorama_temp_comp_layer_min_dimension`

Name suggests minimum temporary UI composition-layer dimension; Valve supplies no detailed help, so exact consumers and behavior remain undocumented.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `128` (disabled, [L974](../../../stable-config/gameinfo.gi#L974)) |
| Experimental | `128` (disabled, [L974](../../../experimental-config/gameinfo.gi#L974)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `128` (disabled, [L1149](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1149)) |

**Valve registration:** default `512`; bounds `not declared … not declared`; flags `defensive developmentonly hidden`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Changing UI composition can affect appearance or stale/missing information. Upstream visual observations are not reproduced, and no measured savings are established.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-panorama_transition_time_factor"></a>
## `ConVars/panorama_transition_time_factor`

Scales UI transition speed: Valve explicitly says 2 is twice as fast, 0.5 half as fast.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `2` (active, [L1153](../../../stable-config/gameinfo.gi#L1153)) |
| Experimental | `2` (active, [L1153](../../../experimental-config/gameinfo.gi#L1153)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `2` (active, [L1328](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1328)) |

**Valve registration:** default `1`; bounds `not declared … not declared`; flags `defensive developmentonly hidden`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** A float representing a scale factor for transitions. 1.0 is normal, 2.0 would be twice as fast as normal, 0.5 half as fast

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested 2 affects transitions only when they run; the earlier panorama_allow_transitions false may make it irrelevant. No FPS benefit is established.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-panorama_worldpanel_update_culling"></a>
## `ConVars/panorama_worldpanel_update_culling`

Name suggests culling updates to in-world UI panels; Valve supplies no detailed help, so exact consumers and behavior remain undocumented.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (disabled, [L975](../../../stable-config/gameinfo.gi#L975)) |
| Experimental | `true` (disabled, [L975](../../../experimental-config/gameinfo.gi#L975)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (disabled, [L1150](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1150)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Changing UI composition can affect appearance or stale/missing information. Upstream visual observations are not reproduced, and no measured savings are established.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-steam_inputhandler_enabled"></a>
## `ConVars/steam_inputhandler_enabled`

Enables Steam Input integration, according to Valve help.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L619](../../../stable-config/gameinfo.gi#L619)) |
| Experimental | `false` (active, [L619](../../../experimental-config/gameinfo.gi#L619)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L806](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L806)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Enable steaminput

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Explicit owner preference: false. The configs wrote it twice until OptimizationLock 4.1 (ff494a9) removed the second occurrence on 2026-11-30; the remaining line keeps the owner's false where upstream writes true. Keep it off across upstream syncs.

**Benefits and trade-offs:** Disables this integration if honored; it does not prove every controller route is disabled or establish a CPU gain.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/60); [evidence 4](https://github.com/ghempy53/deadlock-config/pull/73); [evidence 5](https://github.com/ghempy53/deadlock-config/pull/79); [evidence 6](https://github.com/Sqooky/OptimizationLock/blob/895b7d43ff35ce7dd7f1eeb900fd0fb20988a755/Sqooky%27s%20.gi/gameinfo.gi); [evidence 7](https://github.com/ghempy53/deadlock-config/pull/112); [evidence 8](https://github.com/Sqooky/OptimizationLock/commit/ff494a9732b94ec84a1228ddfe1f475d93cb9aaf).

<a id="setting-convars-v8_maximum_heap_size_mb"></a>
## `ConVars/v8_maximum_heap_size_mb`

Hard maximum for the V8 JavaScript heap, in MB, according to Valve.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1024` (active, [L658](../../../stable-config/gameinfo.gi#L658)) |
| Experimental | `1024` (active, [L658](../../../experimental-config/gameinfo.gi#L658)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1024` (active, [L845](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L845)) |

**Valve registration:** default `512`; bounds `not declared … not declared`; flags `developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Hard limit for the v8 heap size (in mBytes)

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** The requested heap limit is twice the registered 512. This does not establish preallocation, less frequent collection or fewer stutters. Measure peak memory and UI frame times.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-viewmodel_fov"></a>
## `ConVars/viewmodel_fov`

Camera/viewmodel angle control suggested by the name, with no explanatory help in the dump.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L904](../../../stable-config/gameinfo.gi#L904)) |
| Experimental | `0` (active, [L904](../../../experimental-config/gameinfo.gi#L904)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1079](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1079)) |

**Valve registration:** default `54`; bounds `not declared … not declared`; flags `cheat clientdll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** The requested value should not be interpreted as disabling the camera, enabling automatic FOV, or improving latency. Relevance to Deadlock’s hero camera is unverified.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).
