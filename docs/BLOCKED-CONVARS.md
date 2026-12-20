# ConVars flagged gameinfo_cannot_override

Checked 2026-12-19 against build **6913**. [Captured dump](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt) · [Audit and tests](AUDIT.md) · [Evidence rules](SETTING-REFERENCE.md).

The flag prohibits a gameinfo override. It says nothing about availability through other routes. Enforcement was not tested on this build. In the [6842 Hideout probe](research/OWNER-PROBE-2026-11-03.md), r_texture_lod_scale and sc_disable_spotlight_shadows read their registered defaults. That observation alone cannot establish the cause or justify deletion.

## Config occurrences

| Name | Declared default | Stable | Experimental |
| --- | --- | --- | --- |
| [`citadel_hud_objective_health_debug_show_midboss`](reference/generated/interface.md#setting-convars-citadel_hud_objective_health_debug_show_midboss) | `false` | `false` (active, [L648](../stable-config/gameinfo.gi#L648)) | `false` (active, [L648](../experimental-config/gameinfo.gi#L648)) |
| [`citadel_player_outline_enemies`](reference/generated/interface.md#setting-convars-citadel_player_outline_enemies) | `true` | `false` (active, [L1056](../stable-config/gameinfo.gi#L1056)) | `false` (active, [L1056](../experimental-config/gameinfo.gi#L1056)) |
| [`lb_enable_baked_shadows`](reference/generated/rendering.md#setting-convars-lb_enable_baked_shadows) | `true` | `false` (disabled, [L947](../stable-config/gameinfo.gi#L947)) | `false` (disabled, [L947](../experimental-config/gameinfo.gi#L947)) |
| [`lb_enable_dynamic_lights`](reference/generated/rendering.md#setting-convars-lb_enable_dynamic_lights) | `true` | `true` (active, [L613](../stable-config/gameinfo.gi#L613)) | `true` (active, [L613](../experimental-config/gameinfo.gi#L613)) |
| [`lb_enable_envmaps`](reference/generated/rendering.md#setting-convars-lb_enable_envmaps) | `true` | `false` (disabled, [L968](../stable-config/gameinfo.gi#L968)) | `false` (disabled, [L968](../experimental-config/gameinfo.gi#L968)) |
| [`lb_enable_fog_mixed_shadows`](reference/generated/rendering.md#setting-convars-lb_enable_fog_mixed_shadows) | `true` | `false` (active, [L1076](../stable-config/gameinfo.gi#L1076)) | `false` (active, [L1076](../experimental-config/gameinfo.gi#L1076)) |
| [`lb_enable_lights`](reference/generated/rendering.md#setting-convars-lb_enable_lights) | `true` | `0` (active, [L1077](../stable-config/gameinfo.gi#L1077)) | `0` (active, [L1077](../experimental-config/gameinfo.gi#L1077)) |
| [`lb_enable_stationary_lights`](reference/generated/rendering.md#setting-convars-lb_enable_stationary_lights) | `true` | `false` (active, [L674](../stable-config/gameinfo.gi#L674)) | `false` (active, [L674](../experimental-config/gameinfo.gi#L674)) |
| [`lb_max_visible_barn_lights_override`](reference/generated/rendering.md#setting-convars-lb_max_visible_barn_lights_override) | `-1` | `1` (active, [L1079](../stable-config/gameinfo.gi#L1079)) | `1` (active, [L1079](../experimental-config/gameinfo.gi#L1079)) |
| [`lb_mixed_shadows`](reference/generated/rendering.md#setting-convars-lb_mixed_shadows) | `true` | `false` (active, [L1080](../stable-config/gameinfo.gi#L1080)) | `false` (active, [L1080](../experimental-config/gameinfo.gi#L1080)) |
| [`lb_shadow_map_cull_empty_mixed`](reference/generated/rendering.md#setting-convars-lb_shadow_map_cull_empty_mixed) | `false` | `true` (active, [L1082](../stable-config/gameinfo.gi#L1082)) | `true` (active, [L1082](../experimental-config/gameinfo.gi#L1082)) |
| [`r_citadel_depthoffield_enable`](reference/generated/rendering.md#setting-convars-r_citadel_depthoffield_enable) | `false` | `false` (active, [L1090](../stable-config/gameinfo.gi#L1090)) | `false` (active, [L1090](../experimental-config/gameinfo.gi#L1090)) |
| [`r_citadel_gpu_culling`](reference/generated/rendering.md#setting-convars-r_citadel_gpu_culling) | `true` | `true` (active, [L851](../stable-config/gameinfo.gi#L851)) | `true` (active, [L851](../experimental-config/gameinfo.gi#L851)) |
| [`r_citadel_gpu_culling_two_pass`](reference/generated/rendering.md#setting-convars-r_citadel_gpu_culling_two_pass) | `true` | `false` (disabled, [L977](../stable-config/gameinfo.gi#L977)) | `false` (disabled, [L977](../experimental-config/gameinfo.gi#L977)) |
| [`r_citadel_npr_outlines`](reference/generated/rendering.md#setting-convars-r_citadel_npr_outlines) | `true` | `false` (disabled, [L979](../stable-config/gameinfo.gi#L979)) | `false` (disabled, [L979](../experimental-config/gameinfo.gi#L979)) |
| [`r_citadel_npr_outlines_max_dist`](reference/generated/rendering.md#setting-convars-r_citadel_npr_outlines_max_dist) | `1000` | `1` (disabled, [L980](../stable-config/gameinfo.gi#L980)) | `1` (disabled, [L980](../experimental-config/gameinfo.gi#L980)) |
| [`r_citadel_selection_outline2_alpha`](reference/generated/rendering.md#setting-convars-r_citadel_selection_outline2_alpha) | `0.8` | `0.2` (disabled, [L981](../stable-config/gameinfo.gi#L981)) | `0.2` (disabled, [L981](../experimental-config/gameinfo.gi#L981)) |
| [`r_drawskybox`](reference/generated/rendering.md#setting-convars-r_drawskybox) | `true` | `true` (disabled, [L988](../stable-config/gameinfo.gi#L988)) | `true` (disabled, [L988](../experimental-config/gameinfo.gi#L988)) |
| [`r_enable_cubemap_fog`](reference/generated/rendering.md#setting-convars-r_enable_cubemap_fog) | `true` | `false` (active, [L1096](../stable-config/gameinfo.gi#L1096)) | `false` (active, [L1096](../experimental-config/gameinfo.gi#L1096)) |
| [`r_enable_gradient_fog`](reference/generated/rendering.md#setting-convars-r_enable_gradient_fog) | `true` | `false` (active, [L1097](../stable-config/gameinfo.gi#L1097)) | `false` (active, [L1097](../experimental-config/gameinfo.gi#L1097)) |
| [`r_enable_volume_fog`](reference/generated/rendering.md#setting-convars-r_enable_volume_fog) | `true` | `false` (active, [L1098](../stable-config/gameinfo.gi#L1098)) | `false` (active, [L1098](../experimental-config/gameinfo.gi#L1098)) |
| [`r_fallback_texture_lod_scale`](reference/generated/rendering.md#setting-convars-r_fallback_texture_lod_scale) | `2` | `8` (disabled, [L1031](../stable-config/gameinfo.gi#L1031)) | `8` (disabled, [L1031](../experimental-config/gameinfo.gi#L1031)) |
| [`r_texture_lod_scale`](reference/generated/rendering.md#setting-convars-r_texture_lod_scale) | `1` | `8` (active, [L1110](../stable-config/gameinfo.gi#L1110)) | `8` (active, [L1110](../experimental-config/gameinfo.gi#L1110)) |
| [`sc_disable_procedural_layer_rendering`](reference/generated/rendering.md#setting-convars-sc_disable_procedural_layer_rendering) | `false` | `false` (disabled, [L1001](../stable-config/gameinfo.gi#L1001)) | `false` (disabled, [L1001](../experimental-config/gameinfo.gi#L1001)) |
| [`sc_disable_spotlight_shadows`](reference/generated/rendering.md#setting-convars-sc_disable_spotlight_shadows) | `false` | `1` (active, [L1135](../stable-config/gameinfo.gi#L1135)) | `1` (active, [L1135](../experimental-config/gameinfo.gi#L1135)) |

## Complete pinned list (127)

| Name | Declared default |
| --- | --- |
| `citadel_damage_indicator_enemy_display_time` | `2` |
| `citadel_damage_radar_enemy_display_time` | `2` |
| `citadel_enemy_visible_upon_reveal_duration` | `0.7` |
| `citadel_hud_objective_health_debug_show_midboss` | `false` |
| `citadel_player_glow_disabled` | `false` |
| `citadel_player_glow_from_teammate_vision_max_range` | `2000` |
| `citadel_player_outline_allies` | `false` |
| `citadel_player_outline_enemies` | `true` |
| `citadel_player_outline_fade_at_min` | `0` |
| `citadel_player_outline_fade_range_max` | `1400` |
| `citadel_player_outline_fade_range_min` | `400` |
| `csm_max_shadow_dist_override` | `-1` |
| `lb_allow_shadow_rotation` | `true` |
| `lb_csm_fov_override` | `-1` |
| `lb_cull_offscreen_bounce_light_shadows` | `true` |
| `lb_cull_onscreen_bounce_light_shadows` | `false` |
| `lb_debug_light_bounds` | `false` |
| `lb_debug_shadow_atlas` | `false` |
| `lb_debug_shadowtile_atlas` | `false` |
| `lb_debug_silhouette` | `""` |
| `lb_debug_silhouette_sum` | `1` |
| `lb_debug_tiles` | `""` |
| `lb_debug_visualize_fog_shadowed_lights` | `0` |
| `lb_debug_visualize_lights` | `0` |
| `lb_debug_visualize_precomputed_shadow_atlas_lights` | `false` |
| `lb_debug_visualize_shadowed_light_details` | `false` |
| `lb_debug_visualize_shadowed_lights` | `0` |
| `lb_enable_baked_shadows` | `true` |
| `lb_enable_dynamic_lights` | `true` |
| `lb_enable_envmaps` | `true` |
| `lb_enable_fog_mixed_shadows` | `true` |
| `lb_enable_lights` | `true` |
| `lb_enable_stationary_lights` | `true` |
| `lb_enable_sunlight` | `true` |
| `lb_envmap_baked_texture_array` | `true` |
| `lb_max_visible_barn_lights_override` | `-1` |
| `lb_max_visible_envmaps_override` | `-1` |
| `lb_mixed_shadows` | `true` |
| `lb_override_barn_light_fade_sizes` | `[0.05, 0.025]` |
| `lb_override_barn_light_fade_sizes_enable` | `false` |
| `lb_override_barn_light_shadow_fade_sizes` | `[0.1, 0.05]` |
| `lb_shadow_map_cull_empty_mixed` | `false` |
| `lb_shadow_map_culling` | `true` |
| `lb_use_ellipsoid_bounds` | `true` |
| `lb_use_illumination_silhouette` | `true` |
| `lb_use_illumination_volume` | `true` |
| `mat_fullbright` | `0` |
| `r_RainParticleDensity` | `1` |
| `r_citadel_cloak_blur_amount` | `0.01` |
| `r_citadel_cloak_blur_factor_max_roughness` | `1` |
| `r_citadel_cloak_blur_factor_min_roughness` | `1` |
| `r_citadel_cloak_blur_noise_amount` | `0.5` |
| `r_citadel_cloak_color_tint` | `[230, 230, 230, 255]` |
| `r_citadel_cloak_fresnel_effect` | `0` |
| `r_citadel_cloak_intensity` | `1` |
| `r_citadel_cloak_refract_amount` | `0` |
| `r_citadel_depthoffield_aperture_diameter` | `0` |
| `r_citadel_depthoffield_debug` | `false` |
| `r_citadel_depthoffield_enable` | `false` |
| `r_citadel_depthoffield_focus_distance` | `200` |
| `r_citadel_depthoffield_mode` | `0` |
| `r_citadel_depthoffield_sensor_size` | `1` |
| `r_citadel_distancefield_blur` | `true` |
| `r_citadel_distancefield_blur_depth_threshold` | `1` |
| `r_citadel_distancefield_down_sample` | `1` |
| `r_citadel_distancefield_farfield_enable` | `true` |
| `r_citadel_distancefield_farfield_occlusion_length` | `192` |
| `r_citadel_distancefield_farfield_occlusion_start_offset` | `16` |
| `r_citadel_distancefield_farfield_resolution` | `192` |
| `r_citadel_distancefield_farfield_size` | `2048` |
| `r_citadel_distancefield_max_distance` | `2048` |
| `r_citadel_distancefield_min_screen_space_size` | `0.015` |
| `r_citadel_distancefield_occlusion_length` | `48` |
| `r_citadel_distancefield_ray_origin_bias_max` | `3` |
| `r_citadel_distancefield_ray_origin_bias_min` | `0.25` |
| `r_citadel_drop_shadow_direction` | `[0.1, 0.1]` |
| `r_citadel_drop_shadow_flare` | `25` |
| `r_citadel_drop_shadow_max_dist` | `2048` |
| `r_citadel_gpu_culling` | `true` |
| `r_citadel_gpu_culling_shadows` | `false` |
| `r_citadel_gpu_culling_two_pass` | `true` |
| `r_citadel_mboit_quality` | `0` |
| `r_citadel_npr_outlines` | `true` |
| `r_citadel_npr_outlines_max_dist` | `1000` |
| `r_citadel_render_game` | `true` |
| `r_citadel_see_thru_walls_opacity` | `0.3` |
| `r_citadel_selection_outline2_alpha` | `0.8` |
| `r_citadel_selection_outline2_fade_pow` | `1.5` |
| `r_citadel_selection_outline2_offset` | `0.3` |
| `r_citadel_selection_outline2_width` | `4` |
| `r_citadel_snow` | `-1` |
| `r_directlighting` | `true` |
| `r_dof_override_ranges` | `[0, 0, 0, 0]` |
| `r_drawparticles` | `true` |
| `r_drawskybox` | `true` |
| `r_enable_cubemap_fog` | `true` |
| `r_enable_gradient_fog` | `true` |
| `r_enable_volume_fog` | `true` |
| `r_environment_map_roughness_range` | `[0.2, 0.3]` |
| `r_fallback_texture_lod_scale` | `2` |
| `r_nearz` | `-1` |
| `r_particle_cables_cast_shadows` | `true` |
| `r_particle_cables_culling` | `1` |
| `r_particle_cables_culling_bounds_scale` | `1.2` |
| `r_particle_cables_render` | `true` |
| `r_particle_cables_render_meshlets` | `true` |
| `r_particle_cables_visualize_roundness` | `false` |
| `r_particle_multiplier` | `1` |
| `r_postprocess_enable` | `true` |
| `r_render_to_cubemap_debug` | `false` |
| `r_shadows` | `true` |
| `r_texture_lod_scale` | `1` |
| `sc_disable_culling_boxes` | `false` |
| `sc_disable_procedural_layer_rendering` | `false` |
| `sc_disable_spotlight_shadows` | `false` |
| `sc_dump_lists` | `""` |
| `sc_extended_stats` | `false` |
| `sc_fade_distance_scale_override` | `-1` |
| `sc_fog_cull` | `true` |
| `sc_force_lod_level` | `-1` |
| `sc_force_translation_in_projection` | `false` |
| `sc_only_render_opaque` | `false` |
| `sc_only_render_shadowcasters` | `false` |
| `sc_show_cs_skinning_stats` | `false` |
| `sc_show_view_profiler` | `false` |
| `sc_show_vt_stats` | `false` |
| `sv_cheats` | `false` |

Generated by `python3 utils/reference.py`. See [refresh instructions](AFTER-GAME-UPDATE.md).
