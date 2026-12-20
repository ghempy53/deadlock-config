# Rendering, lighting and textures

[Reference index and evidence rules](../../SETTING-REFERENCE.md). Generated; edit the JSON annotations, not this file.

Research date 2026-12-20; Valve-data mirror build 6913. 227 unique setting paths.

## Contents

- [`ConVars/csm_cascade0_override_dist`](#setting-convars-csm_cascade0_override_dist)
- [`ConVars/csm_cascade1_override_dist`](#setting-convars-csm_cascade1_override_dist)
- [`ConVars/csm_cascade2_override_dist`](#setting-convars-csm_cascade2_override_dist)
- [`ConVars/csm_cascade3_override_dist`](#setting-convars-csm_cascade3_override_dist)
- [`ConVars/csm_max_dist_between_caster_and_receiver`](#setting-convars-csm_max_dist_between_caster_and_receiver)
- [`ConVars/csm_max_num_cascades_override`](#setting-convars-csm_max_num_cascades_override)
- [`ConVars/csm_max_visible_dist`](#setting-convars-csm_max_visible_dist)
- [`ConVars/csm_res_override_0`](#setting-convars-csm_res_override_0)
- [`ConVars/csm_res_override_1`](#setting-convars-csm_res_override_1)
- [`ConVars/csm_res_override_2`](#setting-convars-csm_res_override_2)
- [`ConVars/csm_res_override_3`](#setting-convars-csm_res_override_3)
- [`ConVars/csm_viewmodel_farz`](#setting-convars-csm_viewmodel_farz)
- [`ConVars/csm_viewmodel_max_shadow_dist`](#setting-convars-csm_viewmodel_max_shadow_dist)
- [`ConVars/csm_viewmodel_max_visible_dist`](#setting-convars-csm_viewmodel_max_visible_dist)
- [`ConVars/csm_viewmodel_nearz`](#setting-convars-csm_viewmodel_nearz)
- [`ConVars/csm_viewmodel_shadows`](#setting-convars-csm_viewmodel_shadows)
- [`ConVars/fog_enable`](#setting-convars-fog_enable)
- [`ConVars/lb_allow_time_sliced_shadow_map_rendering`](#setting-convars-lb_allow_time_sliced_shadow_map_rendering)
- [`ConVars/lb_barnlight_shadowmap_scale`](#setting-convars-lb_barnlight_shadowmap_scale)
- [`ConVars/lb_bin_slices`](#setting-convars-lb_bin_slices)
- [`ConVars/lb_csm_cascade_size_override`](#setting-convars-lb_csm_cascade_size_override)
- [`ConVars/lb_csm_cross_fade_override`](#setting-convars-lb_csm_cross_fade_override)
- [`ConVars/lb_csm_distance_fade_override`](#setting-convars-lb_csm_distance_fade_override)
- [`ConVars/lb_csm_draw_alpha_tested`](#setting-convars-lb_csm_draw_alpha_tested)
- [`ConVars/lb_csm_draw_translucent`](#setting-convars-lb_csm_draw_translucent)
- [`ConVars/lb_csm_override_staticgeo_cascades`](#setting-convars-lb_csm_override_staticgeo_cascades)
- [`ConVars/lb_csm_override_staticgeo_cascades_value`](#setting-convars-lb_csm_override_staticgeo_cascades_value)
- [`ConVars/lb_csm_receiver_plane_depth_bias`](#setting-convars-lb_csm_receiver_plane_depth_bias)
- [`ConVars/lb_csm_receiver_plane_depth_bias_transmissive_backface`](#setting-convars-lb_csm_receiver_plane_depth_bias_transmissive_backface)
- [`ConVars/lb_cubemap_normalization_max`](#setting-convars-lb_cubemap_normalization_max)
- [`ConVars/lb_cubemap_normalization_roughness_begin`](#setting-convars-lb_cubemap_normalization_roughness_begin)
- [`ConVars/lb_dynamic_shadow_penumbra`](#setting-convars-lb_dynamic_shadow_penumbra)
- [`ConVars/lb_dynamic_shadow_resolution_base`](#setting-convars-lb_dynamic_shadow_resolution_base)
- [`ConVars/lb_dynamic_shadow_resolution_quantization`](#setting-convars-lb_dynamic_shadow_resolution_quantization)
- [`ConVars/lb_enable_baked_shadows`](#setting-convars-lb_enable_baked_shadows)
- [`ConVars/lb_enable_dynamic_lights`](#setting-convars-lb_enable_dynamic_lights)
- [`ConVars/lb_enable_envmaps`](#setting-convars-lb_enable_envmaps)
- [`ConVars/lb_enable_fog_mixed_shadows`](#setting-convars-lb_enable_fog_mixed_shadows)
- [`ConVars/lb_enable_lights`](#setting-convars-lb_enable_lights)
- [`ConVars/lb_enable_newsum`](#setting-convars-lb_enable_newsum)
- [`ConVars/lb_enable_shadow_casting`](#setting-convars-lb_enable_shadow_casting)
- [`ConVars/lb_enable_stationary_lights`](#setting-convars-lb_enable_stationary_lights)
- [`ConVars/lb_max_visible_barn_lights_override`](#setting-convars-lb_max_visible_barn_lights_override)
- [`ConVars/lb_mixed_shadows`](#setting-convars-lb_mixed_shadows)
- [`ConVars/lb_precomputed_shadowmap_enable`](#setting-convars-lb_precomputed_shadowmap_enable)
- [`ConVars/lb_shadow_map_cull_empty_mixed`](#setting-convars-lb_shadow_map_cull_empty_mixed)
- [`ConVars/lb_shadow_texture_height_override`](#setting-convars-lb_shadow_texture_height_override)
- [`ConVars/lb_shadow_texture_width_override`](#setting-convars-lb_shadow_texture_width_override)
- [`ConVars/lb_ssss_samples`](#setting-convars-lb_ssss_samples)
- [`ConVars/lb_sun_csm_size_cull_threshold_texels`](#setting-convars-lb_sun_csm_size_cull_threshold_texels)
- [`ConVars/mat_async_shader_load`](#setting-convars-mat_async_shader_load)
- [`ConVars/mat_colorcorrection`](#setting-convars-mat_colorcorrection)
- [`ConVars/mat_max_lighting_complexity`](#setting-convars-mat_max_lighting_complexity)
- [`ConVars/mat_tonemap_bloom_scale`](#setting-convars-mat_tonemap_bloom_scale)
- [`ConVars/mat_viewportscale`](#setting-convars-mat_viewportscale)
- [`ConVars/r_add_views_in_pre_output`](#setting-convars-r_add_views_in_pre_output)
- [`ConVars/r_aoproxy_cull_dist`](#setting-convars-r_aoproxy_cull_dist)
- [`ConVars/r_arealights`](#setting-convars-r_arealights)
- [`ConVars/r_aspectratio`](#setting-convars-r_aspectratio)
- [`ConVars/r_async_compute_fog`](#setting-convars-r_async_compute_fog)
- [`ConVars/r_character_decal_monitor_render_res`](#setting-convars-r_character_decal_monitor_render_res)
- [`ConVars/r_character_decal_resolution`](#setting-convars-r_character_decal_resolution)
- [`ConVars/r_citadel_clip_sphere_min_opacity`](#setting-convars-r_citadel_clip_sphere_min_opacity)
- [`ConVars/r_citadel_depth_prepass_dynamic_objects`](#setting-convars-r_citadel_depth_prepass_dynamic_objects)
- [`ConVars/r_citadel_depthoffield_enable`](#setting-convars-r_citadel_depthoffield_enable)
- [`ConVars/r_citadel_disable_particle_lights`](#setting-convars-r_citadel_disable_particle_lights)
- [`ConVars/r_citadel_enable_pano_world_blur`](#setting-convars-r_citadel_enable_pano_world_blur)
- [`ConVars/r_citadel_fog_quality`](#setting-convars-r_citadel_fog_quality)
- [`ConVars/r_citadel_fsr_enable_mip_bias`](#setting-convars-r_citadel_fsr_enable_mip_bias)
- [`ConVars/r_citadel_glow_health_bar_debug`](#setting-convars-r_citadel_glow_health_bar_debug)
- [`ConVars/r_citadel_gpu_culling`](#setting-convars-r_citadel_gpu_culling)
- [`ConVars/r_citadel_gpu_culling_two_pass`](#setting-convars-r_citadel_gpu_culling_two_pass)
- [`ConVars/r_citadel_gpu_preview_denoise_passes`](#setting-convars-r_citadel_gpu_preview_denoise_passes)
- [`ConVars/r_citadel_npr_force_solid_outline`](#setting-convars-r_citadel_npr_force_solid_outline)
- [`ConVars/r_citadel_npr_outlines`](#setting-convars-r_citadel_npr_outlines)
- [`ConVars/r_citadel_npr_outlines_max_dist`](#setting-convars-r_citadel_npr_outlines_max_dist)
- [`ConVars/r_citadel_screenspace_particles_full_res`](#setting-convars-r_citadel_screenspace_particles_full_res)
- [`ConVars/r_citadel_selection_outline2_alpha`](#setting-convars-r_citadel_selection_outline2_alpha)
- [`ConVars/r_citadel_shader_quality`](#setting-convars-r_citadel_shader_quality)
- [`ConVars/r_citadel_shadow_caching`](#setting-convars-r_citadel_shadow_caching)
- [`ConVars/r_citadel_shadow_quality`](#setting-convars-r_citadel_shadow_quality)
- [`ConVars/r_citadel_shadowdb`](#setting-convars-r_citadel_shadowdb)
- [`ConVars/r_citadel_ssao_denoise_passes`](#setting-convars-r_citadel_ssao_denoise_passes)
- [`ConVars/r_citadel_ssao_quality`](#setting-convars-r_citadel_ssao_quality)
- [`ConVars/r_citadel_ssao_radius`](#setting-convars-r_citadel_ssao_radius)
- [`ConVars/r_citadel_ssao_thin_occluder_compensation`](#setting-convars-r_citadel_ssao_thin_occluder_compensation)
- [`ConVars/r_citadel_sun_shadow_slope_scale_depth_bias`](#setting-convars-r_citadel_sun_shadow_slope_scale_depth_bias)
- [`ConVars/r_dashboard_render_quality`](#setting-convars-r_dashboard_render_quality)
- [`ConVars/r_decals`](#setting-convars-r_decals)
- [`ConVars/r_decals_default_fade_duration`](#setting-convars-r_decals_default_fade_duration)
- [`ConVars/r_depth_of_field`](#setting-convars-r_depth_of_field)
- [`ConVars/r_distancefield_enable`](#setting-convars-r_distancefield_enable)
- [`ConVars/r_dopixelvisibility`](#setting-convars-r_dopixelvisibility)
- [`ConVars/r_draw3dskybox`](#setting-convars-r_draw3dskybox)
- [`ConVars/r_draw_first_tri_only`](#setting-convars-r_draw_first_tri_only)
- [`ConVars/r_draw_instances`](#setting-convars-r_draw_instances)
- [`ConVars/r_draw_overlays`](#setting-convars-r_draw_overlays)
- [`ConVars/r_draw_particle_children_with_parents`](#setting-convars-r_draw_particle_children_with_parents)
- [`ConVars/r_drawdecals`](#setting-convars-r_drawdecals)
- [`ConVars/r_drawropes`](#setting-convars-r_drawropes)
- [`ConVars/r_drawskybox`](#setting-convars-r_drawskybox)
- [`ConVars/r_drawtracers`](#setting-convars-r_drawtracers)
- [`ConVars/r_drawtracers_firstperson`](#setting-convars-r_drawtracers_firstperson)
- [`ConVars/r_drawviewmodel`](#setting-convars-r_drawviewmodel)
- [`ConVars/r_dx11_software_cmd_lists`](#setting-convars-r_dx11_software_cmd_lists)
- [`ConVars/r_effects_bloom`](#setting-convars-r_effects_bloom)
- [`ConVars/r_enable_cubemap_fog`](#setting-convars-r_enable_cubemap_fog)
- [`ConVars/r_enable_gradient_fog`](#setting-convars-r_enable_gradient_fog)
- [`ConVars/r_enable_rigid_animation`](#setting-convars-r_enable_rigid_animation)
- [`ConVars/r_enable_volume_fog`](#setting-convars-r_enable_volume_fog)
- [`ConVars/r_extra_render_frames`](#setting-convars-r_extra_render_frames)
- [`ConVars/r_fallback_texture_lod_scale`](#setting-convars-r_fallback_texture_lod_scale)
- [`ConVars/r_farz`](#setting-convars-r_farz)
- [`ConVars/r_force_zprepass`](#setting-convars-r_force_zprepass)
- [`ConVars/r_frame_sync_enable`](#setting-convars-r_frame_sync_enable)
- [`ConVars/r_grass_end_fade`](#setting-convars-r_grass_end_fade)
- [`ConVars/r_grass_quality`](#setting-convars-r_grass_quality)
- [`ConVars/r_grass_start_fade`](#setting-convars-r_grass_start_fade)
- [`ConVars/r_hair_ao`](#setting-convars-r_hair_ao)
- [`ConVars/r_hair_indirect_transmittance`](#setting-convars-r_hair_indirect_transmittance)
- [`ConVars/r_hair_shadowtile`](#setting-convars-r_hair_shadowtile)
- [`ConVars/r_haircull_percent`](#setting-convars-r_haircull_percent)
- [`ConVars/r_impacts_alt_orientation`](#setting-convars-r_impacts_alt_orientation)
- [`ConVars/r_late_particle_job_sync`](#setting-convars-r_late_particle_job_sync)
- [`ConVars/r_light_flickering_enabled`](#setting-convars-r_light_flickering_enabled)
- [`ConVars/r_lightmap_bicubic_filtering`](#setting-convars-r_lightmap_bicubic_filtering)
- [`ConVars/r_lightmap_size`](#setting-convars-r_lightmap_size)
- [`ConVars/r_lightmap_size_directional_irradiance`](#setting-convars-r_lightmap_size_directional_irradiance)
- [`ConVars/r_limit_particle_job_duration`](#setting-convars-r_limit_particle_job_duration)
- [`ConVars/r_low_latency`](#setting-convars-r_low_latency)
- [`ConVars/r_mapextents`](#setting-convars-r_mapextents)
- [`ConVars/r_max_portal_render_targets`](#setting-convars-r_max_portal_render_targets)
- [`ConVars/r_monitor_3dskybox`](#setting-convars-r_monitor_3dskybox)
- [`ConVars/r_morphing_enabled`](#setting-convars-r_morphing_enabled)
- [`ConVars/r_multiscattering`](#setting-convars-r_multiscattering)
- [`ConVars/r_opaque`](#setting-convars-r_opaque)
- [`ConVars/r_particle_allowprerender`](#setting-convars-r_particle_allowprerender)
- [`ConVars/r_particle_batch_collections`](#setting-convars-r_particle_batch_collections)
- [`ConVars/r_particle_explicit_fetch`](#setting-convars-r_particle_explicit_fetch)
- [`ConVars/r_particle_fixedrandomseeds`](#setting-convars-r_particle_fixedrandomseeds)
- [`ConVars/r_particle_max_size_cull`](#setting-convars-r_particle_max_size_cull)
- [`ConVars/r_particle_max_texture_layers`](#setting-convars-r_particle_max_texture_layers)
- [`ConVars/r_particle_min_timestep`](#setting-convars-r_particle_min_timestep)
- [`ConVars/r_particle_mixed_resolution_viewstart`](#setting-convars-r_particle_mixed_resolution_viewstart)
- [`ConVars/r_particle_model_new`](#setting-convars-r_particle_model_new)
- [`ConVars/r_particle_model_new8`](#setting-convars-r_particle_model_new8)
- [`ConVars/r_particle_model_per_thread_count`](#setting-convars-r_particle_model_per_thread_count)
- [`ConVars/r_particle_newinput`](#setting-convars-r_particle_newinput)
- [`ConVars/r_particle_skip_postsim`](#setting-convars-r_particle_skip_postsim)
- [`ConVars/r_particle_timescale`](#setting-convars-r_particle_timescale)
- [`ConVars/r_physics_particle_op_spawn_scale`](#setting-convars-r_physics_particle_op_spawn_scale)
- [`ConVars/r_pixelvisibility_partial`](#setting-convars-r_pixelvisibility_partial)
- [`ConVars/r_post_bloom`](#setting-convars-r_post_bloom)
- [`ConVars/r_propsmaxdist`](#setting-convars-r_propsmaxdist)
- [`ConVars/r_render_hair`](#setting-convars-r_render_hair)
- [`ConVars/r_renderdoc_auto_shader_pdbs`](#setting-convars-r_renderdoc_auto_shader_pdbs)
- [`ConVars/r_rendersun`](#setting-convars-r_rendersun)
- [`ConVars/r_ropetranslucent`](#setting-convars-r_ropetranslucent)
- [`ConVars/r_showdebugoverlays`](#setting-convars-r_showdebugoverlays)
- [`ConVars/r_size_cull_threshold`](#setting-convars-r_size_cull_threshold)
- [`ConVars/r_size_cull_threshold_shadow`](#setting-convars-r_size_cull_threshold_shadow)
- [`ConVars/r_skinning_enabled`](#setting-convars-r_skinning_enabled)
- [`ConVars/r_skip_precache_validation_check`](#setting-convars-r_skip_precache_validation_check)
- [`ConVars/r_smooth_morph_normals`](#setting-convars-r_smooth_morph_normals)
- [`ConVars/r_ssao`](#setting-convars-r_ssao)
- [`ConVars/r_ssao_blur`](#setting-convars-r_ssao_blur)
- [`ConVars/r_ssao_strength`](#setting-convars-r_ssao_strength)
- [`ConVars/r_strip_invisible_during_sceneobject_update`](#setting-convars-r_strip_invisible_during_sceneobject_update)
- [`ConVars/r_texture_budget_dynamic`](#setting-convars-r_texture_budget_dynamic)
- [`ConVars/r_texture_budget_threshold`](#setting-convars-r_texture_budget_threshold)
- [`ConVars/r_texture_budget_update_period`](#setting-convars-r_texture_budget_update_period)
- [`ConVars/r_texture_lod_scale`](#setting-convars-r_texture_lod_scale)
- [`ConVars/r_texture_nonstreaming_load`](#setting-convars-r_texture_nonstreaming_load)
- [`ConVars/r_texture_pool_reduce_rate`](#setting-convars-r_texture_pool_reduce_rate)
- [`ConVars/r_texture_pool_size`](#setting-convars-r_texture_pool_size)
- [`ConVars/r_texture_stream_max_resolution`](#setting-convars-r_texture_stream_max_resolution)
- [`ConVars/r_texture_stream_mip_bias`](#setting-convars-r_texture_stream_mip_bias)
- [`ConVars/r_texture_stream_resolution_bias`](#setting-convars-r_texture_stream_resolution_bias)
- [`ConVars/r_texturefilteringquality`](#setting-convars-r_texturefilteringquality)
- [`ConVars/r_translucent`](#setting-convars-r_translucent)
- [`ConVars/r_update_particles_on_render_only_frames`](#setting-convars-r_update_particles_on_render_only_frames)
- [`ConVars/r_vma_defrag_algorithm`](#setting-convars-r_vma_defrag_algorithm)
- [`ConVars/r_wait_on_present`](#setting-convars-r_wait_on_present)
- [`ConVars/r_world_wind_frequency_grass`](#setting-convars-r_world_wind_frequency_grass)
- [`ConVars/r_world_wind_frequency_trees`](#setting-convars-r_world_wind_frequency_trees)
- [`ConVars/r_world_wind_strength`](#setting-convars-r_world_wind_strength)
- [`ConVars/sc_aggregate_bvh_threshold`](#setting-convars-sc_aggregate_bvh_threshold)
- [`ConVars/sc_aggregate_gpu_culling_show_culled`](#setting-convars-sc_aggregate_gpu_culling_show_culled)
- [`ConVars/sc_aggregate_gpu_vis_culling`](#setting-convars-sc_aggregate_gpu_vis_culling)
- [`ConVars/sc_aggregate_indirect_draw_compaction_threshold`](#setting-convars-sc_aggregate_indirect_draw_compaction_threshold)
- [`ConVars/sc_aggregate_render_mesh_shader`](#setting-convars-sc_aggregate_render_mesh_shader)
- [`ConVars/sc_aggregate_rtproxy_instanced_geo`](#setting-convars-sc_aggregate_rtproxy_instanced_geo)
- [`ConVars/sc_aggregate_rtproxy_unique_geo`](#setting-convars-sc_aggregate_rtproxy_unique_geo)
- [`ConVars/sc_aggregate_show_outside_vis`](#setting-convars-sc_aggregate_show_outside_vis)
- [`ConVars/sc_allow_dithered_lod`](#setting-convars-sc_allow_dithered_lod)
- [`ConVars/sc_cache_envmap_lpv_lookup`](#setting-convars-sc_cache_envmap_lpv_lookup)
- [`ConVars/sc_clutter_density_full_size`](#setting-convars-sc_clutter_density_full_size)
- [`ConVars/sc_clutter_density_none_size`](#setting-convars-sc_clutter_density_none_size)
- [`ConVars/sc_clutter_enable`](#setting-convars-sc_clutter_enable)
- [`ConVars/sc_disable_procedural_layer_rendering`](#setting-convars-sc_disable_procedural_layer_rendering)
- [`ConVars/sc_disable_spotlight_shadows`](#setting-convars-sc_disable_spotlight_shadows)
- [`ConVars/sc_dithered_lod_transition_amt`](#setting-convars-sc_dithered_lod_transition_amt)
- [`ConVars/sc_force_materials_batchable`](#setting-convars-sc_force_materials_batchable)
- [`ConVars/sc_hdr_enabled_override`](#setting-convars-sc_hdr_enabled_override)
- [`ConVars/sc_instanced_mesh_enable`](#setting-convars-sc_instanced_mesh_enable)
- [`ConVars/sc_instanced_mesh_gpu_density_culling`](#setting-convars-sc_instanced_mesh_gpu_density_culling)
- [`ConVars/sc_instanced_mesh_lod_bias`](#setting-convars-sc_instanced_mesh_lod_bias)
- [`ConVars/sc_instanced_mesh_lod_bias_shadow`](#setting-convars-sc_instanced_mesh_lod_bias_shadow)
- [`ConVars/sc_instanced_mesh_motion_vectors`](#setting-convars-sc_instanced_mesh_motion_vectors)
- [`ConVars/sc_instanced_mesh_opaque_fade`](#setting-convars-sc_instanced_mesh_opaque_fade)
- [`ConVars/sc_instanced_mesh_size_cull_bias`](#setting-convars-sc_instanced_mesh_size_cull_bias)
- [`ConVars/sc_instanced_mesh_size_cull_bias_shadow`](#setting-convars-sc_instanced_mesh_size_cull_bias_shadow)
- [`ConVars/sc_layer_batch_threshold`](#setting-convars-sc_layer_batch_threshold)
- [`ConVars/sc_layer_batch_threshold_fullsort`](#setting-convars-sc_layer_batch_threshold_fullsort)
- [`ConVars/sc_max_framebuffer_copies_per_layer`](#setting-convars-sc_max_framebuffer_copies_per_layer)
- [`ConVars/sc_screen_size_lod_scale_override`](#setting-convars-sc_screen_size_lod_scale_override)
- [`ConVars/sc_skip_traversal`](#setting-convars-sc_skip_traversal)
- [`ConVars/sc_throw_away_all_layers`](#setting-convars-sc_throw_away_all_layers)
- [`ConVars/sparseshadowtree_disable_add_layers`](#setting-convars-sparseshadowtree_disable_add_layers)
- [`ConVars/sparseshadowtree_disable_for_viewmodel`](#setting-convars-sparseshadowtree_disable_for_viewmodel)
- [`ConVars/sparseshadowtree_enable_rendering`](#setting-convars-sparseshadowtree_enable_rendering)
- [`ConVars/sparseshadowtree_leaf_precision_viewmodel`](#setting-convars-sparseshadowtree_leaf_precision_viewmodel)
- [`ConVars/vis_sunlight_enable`](#setting-convars-vis_sunlight_enable)
- [`ConVars/volume_fog_enable_jitter`](#setting-convars-volume_fog_enable_jitter)
- [`ConVars/volume_fog_intermediate_textures_hdr`](#setting-convars-volume_fog_intermediate_textures_hdr)
- [`ConVars/wind_system_default_resolution_xy`](#setting-convars-wind_system_default_resolution_xy)
- [`ConVars/wind_system_temporal_smoothing`](#setting-convars-wind_system_temporal_smoothing)

<a id="setting-convars-csm_cascade0_override_dist"></a>
## `ConVars/csm_cascade0_override_dist`

Registered lighting, shadows or post-processing control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L931](../../../stable-config/gameinfo.gi#L931)) |
| Experimental | `0` (active, [L931](../../../experimental-config/gameinfo.gi#L931)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1106](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1106)) |

**Valve registration:** default `-1`; bounds `not declared … not declared`; flags `cheat`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-csm_cascade1_override_dist"></a>
## `ConVars/csm_cascade1_override_dist`

Registered lighting, shadows or post-processing control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L932](../../../stable-config/gameinfo.gi#L932)) |
| Experimental | `0` (active, [L932](../../../experimental-config/gameinfo.gi#L932)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1107](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1107)) |

**Valve registration:** default `-1`; bounds `not declared … not declared`; flags `cheat`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-csm_cascade2_override_dist"></a>
## `ConVars/csm_cascade2_override_dist`

Registered lighting, shadows or post-processing control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L933](../../../stable-config/gameinfo.gi#L933)) |
| Experimental | `0` (active, [L933](../../../experimental-config/gameinfo.gi#L933)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1108](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1108)) |

**Valve registration:** default `-1`; bounds `not declared … not declared`; flags `cheat`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-csm_cascade3_override_dist"></a>
## `ConVars/csm_cascade3_override_dist`

Registered lighting, shadows or post-processing control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L934](../../../stable-config/gameinfo.gi#L934)) |
| Experimental | `0` (active, [L934](../../../experimental-config/gameinfo.gi#L934)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1109](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1109)) |

**Valve registration:** default `-1`; bounds `not declared … not declared`; flags `cheat`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-csm_max_dist_between_caster_and_receiver"></a>
## `ConVars/csm_max_dist_between_caster_and_receiver`

Registered shadow caster/receiver distance control whose help calls it the default pushback. Units and exact behavior remain unverified.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L935](../../../stable-config/gameinfo.gi#L935)) |
| Experimental | `0` (active, [L935](../../../experimental-config/gameinfo.gi#L935)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1110](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1110)) |

**Valve registration:** default `15000`; bounds `not declared … not declared`; flags `cheat`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** default pushback

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-csm_max_num_cascades_override"></a>
## `ConVars/csm_max_num_cascades_override`

Overrides how many cascades sunlight shadows use; the help does not establish that fewer cascades necessarily improve this configuration.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `2` (active, [L936](../../../stable-config/gameinfo.gi#L936)) |
| Experimental | `2` (active, [L936](../../../experimental-config/gameinfo.gi#L936)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `2` (active, [L1111](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1111)) |

**Valve registration:** default `-1`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Number of cascades in sunlight shadow

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-csm_max_visible_dist"></a>
## `ConVars/csm_max_visible_dist`

Registered lighting, shadows or post-processing control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L937](../../../stable-config/gameinfo.gi#L937)) |
| Experimental | `0` (active, [L937](../../../experimental-config/gameinfo.gi#L937)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1112](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1112)) |

**Valve registration:** default `7500`; bounds `not declared … not declared`; flags `cheat`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-csm_res_override_0"></a>
## `ConVars/csm_res_override_0`

Registered lighting, shadows or post-processing control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L938](../../../stable-config/gameinfo.gi#L938)) |
| Experimental | `1` (active, [L938](../../../experimental-config/gameinfo.gi#L938)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L1113](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1113)) |

**Valve registration:** default `0`; bounds `not declared … not declared`; flags `cheat`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-csm_res_override_1"></a>
## `ConVars/csm_res_override_1`

Registered lighting, shadows or post-processing control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L939](../../../stable-config/gameinfo.gi#L939)) |
| Experimental | `1` (active, [L939](../../../experimental-config/gameinfo.gi#L939)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L1114](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1114)) |

**Valve registration:** default `0`; bounds `not declared … not declared`; flags `cheat`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-csm_res_override_2"></a>
## `ConVars/csm_res_override_2`

Registered lighting, shadows or post-processing control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L940](../../../stable-config/gameinfo.gi#L940)) |
| Experimental | `1` (active, [L940](../../../experimental-config/gameinfo.gi#L940)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L1115](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1115)) |

**Valve registration:** default `0`; bounds `not declared … not declared`; flags `cheat`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-csm_res_override_3"></a>
## `ConVars/csm_res_override_3`

Registered lighting, shadows or post-processing control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L941](../../../stable-config/gameinfo.gi#L941)) |
| Experimental | `1` (active, [L941](../../../experimental-config/gameinfo.gi#L941)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L1116](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1116)) |

**Valve registration:** default `0`; bounds `not declared … not declared`; flags `cheat`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-csm_viewmodel_farz"></a>
## `ConVars/csm_viewmodel_farz`

Candidate lighting, shadows or post-processing control inherited in the config, but absent from the pinned ConVar dump. Current registration, meaning, and effect remain unknown; absence from one dump does not establish removal.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L878](../../../stable-config/gameinfo.gi#L878)) |
| Experimental | `1` (active, [L878](../../../experimental-config/gameinfo.gi#L878)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L1053](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1053)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for absence from the current ConVar dump. Recognition and runtime behavior remain unresolved. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-csm_viewmodel_max_shadow_dist"></a>
## `ConVars/csm_viewmodel_max_shadow_dist`

Registered lighting, shadows or post-processing control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L879](../../../stable-config/gameinfo.gi#L879)) |
| Experimental | `1` (active, [L879](../../../experimental-config/gameinfo.gi#L879)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L1054](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1054)) |

**Valve registration:** default `21`; bounds `not declared … not declared`; flags `cheat`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-csm_viewmodel_max_visible_dist"></a>
## `ConVars/csm_viewmodel_max_visible_dist`

Registered lighting, shadows or post-processing control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L880](../../../stable-config/gameinfo.gi#L880)) |
| Experimental | `1` (active, [L880](../../../experimental-config/gameinfo.gi#L880)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L1055](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1055)) |

**Valve registration:** default `1000`; bounds `not declared … not declared`; flags `cheat`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-csm_viewmodel_nearz"></a>
## `ConVars/csm_viewmodel_nearz`

Registered lighting, shadows or post-processing control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `512` (active, [L881](../../../stable-config/gameinfo.gi#L881)) |
| Experimental | `512` (active, [L881](../../../experimental-config/gameinfo.gi#L881)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `512` (active, [L1056](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1056)) |

**Valve registration:** default `0.5`; bounds `not declared … not declared`; flags `cheat`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-csm_viewmodel_shadows"></a>
## `ConVars/csm_viewmodel_shadows`

Registered lighting, shadows or post-processing control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L942](../../../stable-config/gameinfo.gi#L942)) |
| Experimental | `false` (active, [L942](../../../experimental-config/gameinfo.gi#L942)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1117](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1117)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-fog_enable"></a>
## `ConVars/fog_enable`

Enables fog. The cheat flag and interaction with separate gameinfo-blocked fog switches require runtime verification.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L1006](../../../stable-config/gameinfo.gi#L1006)) |
| Experimental | `false` (active, [L1006](../../../experimental-config/gameinfo.gi#L1006)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1181](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1181)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat clientdll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Enable fog

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-lb_allow_time_sliced_shadow_map_rendering"></a>
## `ConVars/lb_allow_time_sliced_shadow_map_rendering`

Candidate lighting, shadows or post-processing control inherited in the config, but absent from the pinned ConVar dump. Current registration, meaning, and effect remain unknown; absence from one dump does not establish removal.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L1067](../../../stable-config/gameinfo.gi#L1067)) |
| Experimental | `false` (active, [L1067](../../../experimental-config/gameinfo.gi#L1067)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1242](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1242)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for absence from the current ConVar dump. Recognition and runtime behavior remain unresolved. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-lb_barnlight_shadowmap_scale"></a>
## `ConVars/lb_barnlight_shadowmap_scale`

Scales computed barn-light shadowmap size. The behavior of zero is not explained by the help, so zero must not be promoted to a verified disable switch.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L733](../../../stable-config/gameinfo.gi#L733)) |
| Experimental | `0` (active, [L733](../../../experimental-config/gameinfo.gi#L733)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L908](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L908)) |

**Valve registration:** default `1`; bounds `not declared … not declared`; flags `release`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Scale for computed barnlight shadowmap size

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-lb_bin_slices"></a>
## `ConVars/lb_bin_slices`

Registered lighting, shadows or post-processing control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1068](../../../stable-config/gameinfo.gi#L1068)) |
| Experimental | `0` (active, [L1068](../../../experimental-config/gameinfo.gi#L1068)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1243](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1243)) |

**Valve registration:** default `8192`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-lb_csm_cascade_size_override"></a>
## `ConVars/lb_csm_cascade_size_override`

Overrides the width and height of individual cascaded shadow maps; this is a size value, not merely a boolean enable switch.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L734](../../../stable-config/gameinfo.gi#L734)) |
| Experimental | `1` (active, [L734](../../../experimental-config/gameinfo.gi#L734)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L909](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L909)) |

**Valve registration:** default `-1`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Override width/height of individual cascades in the CSM

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-lb_csm_cross_fade_override"></a>
## `ConVars/lb_csm_cross_fade_override`

The captured Valve help documents this control in lighting, shadows or post-processing. No additional Deadlock-specific implementation detail was established beyond the help reproduced in the reference.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1069](../../../stable-config/gameinfo.gi#L1069)) |
| Experimental | `0` (active, [L1069](../../../experimental-config/gameinfo.gi#L1069)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1244](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1244)) |

**Valve registration:** default `-1`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Override CSM cross fade amount

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-lb_csm_distance_fade_override"></a>
## `ConVars/lb_csm_distance_fade_override`

The captured Valve help documents this control in lighting, shadows or post-processing. No additional Deadlock-specific implementation detail was established beyond the help reproduced in the reference.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1070](../../../stable-config/gameinfo.gi#L1070)) |
| Experimental | `0` (active, [L1070](../../../experimental-config/gameinfo.gi#L1070)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1245](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1245)) |

**Valve registration:** default `-1`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Override CSM distance fade

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-lb_csm_draw_alpha_tested"></a>
## `ConVars/lb_csm_draw_alpha_tested`

Registered lighting, shadows or post-processing control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L735](../../../stable-config/gameinfo.gi#L735)) |
| Experimental | `0` (active, [L735](../../../experimental-config/gameinfo.gi#L735)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L910](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L910)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-lb_csm_draw_translucent"></a>
## `ConVars/lb_csm_draw_translucent`

Registered lighting, shadows or post-processing control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L736](../../../stable-config/gameinfo.gi#L736)) |
| Experimental | `0` (active, [L736](../../../experimental-config/gameinfo.gi#L736)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L911](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L911)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-lb_csm_override_staticgeo_cascades"></a>
## `ConVars/lb_csm_override_staticgeo_cascades`

Enables the companion override choosing which cascades render static objects.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L737](../../../stable-config/gameinfo.gi#L737)) |
| Experimental | `true` (active, [L737](../../../experimental-config/gameinfo.gi#L737)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L912](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L912)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Override Cascades that will render static objects with lb_csm_override_staticgeo_cascades_value

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-lb_csm_override_staticgeo_cascades_value"></a>
## `ConVars/lb_csm_override_staticgeo_cascades_value`

Supplies the static-geometry cascade override value when the companion switch is enabled. The declared default is -1, while the config uses the text true; boolean-to-integer parsing and the valid selection encoding are not established here.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L738](../../../stable-config/gameinfo.gi#L738)) |
| Experimental | `true` (active, [L738](../../../experimental-config/gameinfo.gi#L738)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L913](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L913)) |

**Valve registration:** default `-1`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** If lb_csm_override_staticgeo_cascades, override value used to determine which cascades render static objects

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-lb_csm_receiver_plane_depth_bias"></a>
## `ConVars/lb_csm_receiver_plane_depth_bias`

Adjusts shader depth bias for shadow receivers. Valve help notes interaction with render-state bias; zero is not evidence of improved performance.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1071](../../../stable-config/gameinfo.gi#L1071)) |
| Experimental | `0` (active, [L1071](../../../experimental-config/gameinfo.gi#L1071)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1246](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1246)) |

**Valve registration:** default `0.000015`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Shader depth bias applied to shadow receiver (Note this conflicts with renderstate depth bias, both now default to 0)

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-lb_csm_receiver_plane_depth_bias_transmissive_backface"></a>
## `ConVars/lb_csm_receiver_plane_depth_bias_transmissive_backface`

Adjusts depth bias for transmissive back-face geometry receiving shadows.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1072](../../../stable-config/gameinfo.gi#L1072)) |
| Experimental | `0` (active, [L1072](../../../experimental-config/gameinfo.gi#L1072)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1247](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1247)) |

**Valve registration:** default `0.00015`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Depth bias applied to shadow receiver for transmissive backface geo (based on renderstate depthbias being 0)

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-lb_cubemap_normalization_max"></a>
## `ConVars/lb_cubemap_normalization_max`

Registered control related to cubemap normalization. Stock gameinfo sets 1 with a comment identifying the intent as disabling cubemap brightening; the implementation is not described.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L1305](../../../stable-config/gameinfo.gi#L1305)) |
| Experimental | `1` (active, [L1305](../../../experimental-config/gameinfo.gi#L1305)) |
| Stock gameinfo override | `1` (active, [L656](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L656)) |
| OptimizationLock pinned upstream | `1` (active, [L1480](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1480)) |

**Valve registration:** default `32`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. Valve stock gameinfo also assigns this key; distinguish that startup override from the engine-declared default.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-lb_cubemap_normalization_roughness_begin"></a>
## `ConVars/lb_cubemap_normalization_roughness_begin`

Registered cubemap-normalization roughness control with no explanatory help. A verified roughness mapping or benefit was not found.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0.01` (active, [L1073](../../../stable-config/gameinfo.gi#L1073)) |
| Experimental | `0.01` (active, [L1073](../../../experimental-config/gameinfo.gi#L1073)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0.01` (active, [L1248](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1248)) |

**Valve registration:** default `0.1`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-lb_dynamic_shadow_penumbra"></a>
## `ConVars/lb_dynamic_shadow_penumbra`

Adjusts shadow penumbra according to light size.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L1074](../../../stable-config/gameinfo.gi#L1074)) |
| Experimental | `false` (active, [L1074](../../../experimental-config/gameinfo.gi#L1074)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1249](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1249)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Adjust shadow penumbra based on light size

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-lb_dynamic_shadow_resolution_base"></a>
## `ConVars/lb_dynamic_shadow_resolution_base`

Sets the base dynamic-shadow resolution for a light occupying the screen. Smaller requested maps imply less detail if honored; no speedup was measured.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `16` (active, [L739](../../../stable-config/gameinfo.gi#L739)) |
| Experimental | `16` (active, [L739](../../../experimental-config/gameinfo.gi#L739)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `16` (active, [L914](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L914)) |

**Valve registration:** default `1024`; bounds `128 … 2048`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Base resolution for dynamic shadowmap sizing.  Shadowmap size of a screen sized light

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Outside declared bounds** 16. Rejection or clamping unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-lb_dynamic_shadow_resolution_quantization"></a>
## `ConVars/lb_dynamic_shadow_resolution_quantization`

Sets the quantization of computed dynamic-shadow sizes. The help does not establish which sizes are allocated for current scenes.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `8` (active, [L1075](../../../stable-config/gameinfo.gi#L1075)) |
| Experimental | `8` (active, [L1075](../../../experimental-config/gameinfo.gi#L1075)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `8` (active, [L1250](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1250)) |

**Valve registration:** default `64`; bounds `8 … 128`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Quantization of dynamically computed shadow size

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-lb_enable_baked_shadows"></a>
## `ConVars/lb_enable_baked_shadows`

The captured Valve help documents this control in lighting, shadows or post-processing. No additional Deadlock-specific implementation detail was established beyond the help reproduced in the reference.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (disabled, [L947](../../../stable-config/gameinfo.gi#L947)) |
| Experimental | `false` (disabled, [L947](../../../experimental-config/gameinfo.gi#L947)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (disabled, [L1122](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1122)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat developmentonly gameinfo_cannot_override menubar_item`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** SceneSystem/LightBinner/Enable Baked Shadows

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Former variant difference: OptimizationLock 3.6 commented this line out and PR #75 carried that into stable, which keeps the disabled line; experimental kept the active 3.5.3 false request until its 2026-10-27 reset to stable; both now keep the disabled line. Upstream comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Flagged gameinfo_cannot_override: this file is not an authorized override for this ConVar. Two such lines read Valve's defaults at runtime (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/75).

<a id="setting-convars-lb_enable_dynamic_lights"></a>
## `ConVars/lb_enable_dynamic_lights`

Controls dynamic light rendering. The request matches the registered default.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** blocked through gameinfo.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L613](../../../stable-config/gameinfo.gi#L613)) |
| Experimental | `true` (active, [L613](../../../experimental-config/gameinfo.gi#L613)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L800](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L800)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat developmentonly gameinfo_cannot_override`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Allows rendering dynamic lights

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Flagged gameinfo_cannot_override: this file is not an authorized override for this ConVar. Two such lines read Valve's defaults at runtime (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-lb_enable_envmaps"></a>
## `ConVars/lb_enable_envmaps`

The captured Valve help documents this control in lighting, shadows or post-processing. No additional Deadlock-specific implementation detail was established beyond the help reproduced in the reference.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (disabled, [L968](../../../stable-config/gameinfo.gi#L968)) |
| Experimental | `false` (disabled, [L968](../../../experimental-config/gameinfo.gi#L968)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (disabled, [L1143](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1143)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat developmentonly gameinfo_cannot_override menubar_item`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** SceneSystem/LightBinner/Enable EnvMaps

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Flagged gameinfo_cannot_override: this file is not an authorized override for this ConVar. Two such lines read Valve's defaults at runtime (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-lb_enable_fog_mixed_shadows"></a>
## `ConVars/lb_enable_fog_mixed_shadows`

The captured Valve help documents this control in lighting, shadows or post-processing. No additional Deadlock-specific implementation detail was established beyond the help reproduced in the reference.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** blocked through gameinfo.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L1076](../../../stable-config/gameinfo.gi#L1076)) |
| Experimental | `false` (active, [L1076](../../../experimental-config/gameinfo.gi#L1076)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1251](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1251)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat developmentonly gameinfo_cannot_override menubar_item`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** SceneSystem/LightBinner/Enable Fog Mixed Shadows

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Flagged gameinfo_cannot_override: this file is not an authorized override for this ConVar. Two such lines read Valve's defaults at runtime (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-lb_enable_lights"></a>
## `ConVars/lb_enable_lights`

The captured Valve help documents this control in lighting, shadows or post-processing. No additional Deadlock-specific implementation detail was established beyond the help reproduced in the reference.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** blocked through gameinfo.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1077](../../../stable-config/gameinfo.gi#L1077)) |
| Experimental | `0` (active, [L1077](../../../experimental-config/gameinfo.gi#L1077)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1252](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1252)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat developmentonly gameinfo_cannot_override menubar_item`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** SceneSystem/LightBinner/Enable Lights

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Flagged gameinfo_cannot_override: this file is not an authorized override for this ConVar. Two such lines read Valve's defaults at runtime (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-lb_enable_newsum"></a>
## `ConVars/lb_enable_newsum`

Candidate lighting, shadows or post-processing control inherited in the config, but absent from the pinned ConVar dump. Current registration, meaning, and effect remain unknown; absence from one dump does not establish removal.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L1078](../../../stable-config/gameinfo.gi#L1078)) |
| Experimental | `false` (active, [L1078](../../../experimental-config/gameinfo.gi#L1078)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1253](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1253)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for absence from the current ConVar dump. Recognition and runtime behavior remain unresolved. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-lb_enable_shadow_casting"></a>
## `ConVars/lb_enable_shadow_casting`

Allows stationary and dynamic lights to cast shadows. Its absence from the gameinfo blocklist does not by itself verify this setting takes effect.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L740](../../../stable-config/gameinfo.gi#L740)) |
| Experimental | `0` (active, [L740](../../../experimental-config/gameinfo.gi#L740)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L915](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L915)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Allow stationary/dynamic lights to cast shadows.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-lb_enable_stationary_lights"></a>
## `ConVars/lb_enable_stationary_lights`

Controls stationary or mixed lights.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** blocked through gameinfo.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L674](../../../stable-config/gameinfo.gi#L674)) |
| Experimental | `false` (active, [L674](../../../experimental-config/gameinfo.gi#L674)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L849](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L849)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat developmentonly gameinfo_cannot_override`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Allows rendering stationary/mixed lights

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Flagged gameinfo_cannot_override: this file is not an authorized override for this ConVar. Two such lines read Valve's defaults at runtime (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-lb_max_visible_barn_lights_override"></a>
## `ConVars/lb_max_visible_barn_lights_override`

The captured Valve help documents this control in lighting, shadows or post-processing. No additional Deadlock-specific implementation detail was established beyond the help reproduced in the reference.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** blocked through gameinfo.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L1079](../../../stable-config/gameinfo.gi#L1079)) |
| Experimental | `1` (active, [L1079](../../../experimental-config/gameinfo.gi#L1079)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L1254](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1254)) |

**Valve registration:** default `-1`; bounds `not declared … not declared`; flags `cheat developmentonly gameinfo_cannot_override`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Override maximum visible barn lights

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Flagged gameinfo_cannot_override: this file is not an authorized override for this ConVar. Two such lines read Valve's defaults at runtime (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-lb_mixed_shadows"></a>
## `ConVars/lb_mixed_shadows`

The captured Valve help documents this control in lighting, shadows or post-processing. No additional Deadlock-specific implementation detail was established beyond the help reproduced in the reference.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** blocked through gameinfo.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L1080](../../../stable-config/gameinfo.gi#L1080)) |
| Experimental | `false` (active, [L1080](../../../experimental-config/gameinfo.gi#L1080)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1255](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1255)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat developmentonly gameinfo_cannot_override menubar_item`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** SceneSystem/LightBinner/Enable Mixed Shadows

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Flagged gameinfo_cannot_override: this file is not an authorized override for this ConVar. Two such lines read Valve's defaults at runtime (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-lb_precomputed_shadowmap_enable"></a>
## `ConVars/lb_precomputed_shadowmap_enable`

Registered lighting, shadows or post-processing control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L1081](../../../stable-config/gameinfo.gi#L1081)) |
| Experimental | `false` (active, [L1081](../../../experimental-config/gameinfo.gi#L1081)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1256](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1256)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-lb_shadow_map_cull_empty_mixed"></a>
## `ConVars/lb_shadow_map_cull_empty_mixed`

The captured Valve help documents this control in lighting, shadows or post-processing. No additional Deadlock-specific implementation detail was established beyond the help reproduced in the reference.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** blocked through gameinfo.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L1082](../../../stable-config/gameinfo.gi#L1082)) |
| Experimental | `true` (active, [L1082](../../../experimental-config/gameinfo.gi#L1082)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L1257](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1257)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `cheat gameinfo_cannot_override`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Don't render shadows for mixed shadowmaps with no dynamics objects in view

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Flagged gameinfo_cannot_override: this file is not an authorized override for this ConVar. Two such lines read Valve's defaults at runtime (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-lb_shadow_texture_height_override"></a>
## `ConVars/lb_shadow_texture_height_override`

The captured Valve help documents this control in texture streaming, sampling or lightmap resources. No additional Deadlock-specific implementation detail was established beyond the help reproduced in the reference.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `16` (active, [L1083](../../../stable-config/gameinfo.gi#L1083)) |
| Experimental | `16` (active, [L1083](../../../experimental-config/gameinfo.gi#L1083)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `16` (active, [L1258](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1258)) |

**Valve registration:** default `-1`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Override height of shadow atlas texture

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Texture detail, sampling quality, memory pressure, and streaming I/O can trade against each other. Neither a larger pool nor coarser mips proves an FPS improvement; these are not guaranteed to be GPU-only costs.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-lb_shadow_texture_width_override"></a>
## `ConVars/lb_shadow_texture_width_override`

The captured Valve help documents this control in texture streaming, sampling or lightmap resources. No additional Deadlock-specific implementation detail was established beyond the help reproduced in the reference.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `16` (active, [L1084](../../../stable-config/gameinfo.gi#L1084)) |
| Experimental | `16` (active, [L1084](../../../experimental-config/gameinfo.gi#L1084)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `16` (active, [L1259](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1259)) |

**Valve registration:** default `-1`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Override width of shadow atlas texture

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Texture detail, sampling quality, memory pressure, and streaming I/O can trade against each other. Neither a larger pool nor coarser mips proves an FPS improvement; these are not guaranteed to be GPU-only costs.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-lb_ssss_samples"></a>
## `ConVars/lb_ssss_samples`

Controls the subsurface sample count. The dump does not document the rendering path or a visual-quality floor.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L741](../../../stable-config/gameinfo.gi#L741)) |
| Experimental | `0` (active, [L741](../../../experimental-config/gameinfo.gi#L741)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L916](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L916)) |

**Valve registration:** default `11`; bounds `3 … 15`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Subsurface sample count

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Outside declared bounds** 0. Rejection or clamping unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-lb_sun_csm_size_cull_threshold_texels"></a>
## `ConVars/lb_sun_csm_size_cull_threshold_texels`

Sets the shadow-map size threshold, in texels, below which an object is culled.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `60` (active, [L742](../../../stable-config/gameinfo.gi#L742)) |
| Experimental | `60` (active, [L742](../../../experimental-config/gameinfo.gi#L742)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `60` (active, [L917](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L917)) |

**Valve registration:** default `10`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Size, in texels, where we will cull an object in the shadowmap

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-mat_async_shader_load"></a>
## `ConVars/mat_async_shader_load`

Candidate rendering control inherited in the config, but absent from the pinned ConVar dump. Current registration, meaning, and effect remain unknown; absence from one dump does not establish removal.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L751](../../../stable-config/gameinfo.gi#L751)) |
| Experimental | `1` (active, [L751](../../../experimental-config/gameinfo.gi#L751)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L926](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L926)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for absence from the current ConVar dump. Recognition and runtime behavior remain unresolved. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-mat_colorcorrection"></a>
## `ConVars/mat_colorcorrection`

Registered color-correction switch. No documented performance benefit is attached to retaining the default enabled value.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L779](../../../stable-config/gameinfo.gi#L779)) |
| Experimental | `1` (active, [L779](../../../experimental-config/gameinfo.gi#L779)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L954](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L954)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-mat_max_lighting_complexity"></a>
## `ConVars/mat_max_lighting_complexity`

Registered lighting, shadows or post-processing control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L752](../../../stable-config/gameinfo.gi#L752)) |
| Experimental | `0` (active, [L752](../../../experimental-config/gameinfo.gi#L752)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L927](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L927)) |

**Valve registration:** default `8`; bounds `not declared … not declared`; flags `cheat`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-mat_tonemap_bloom_scale"></a>
## `ConVars/mat_tonemap_bloom_scale`

Registered bloom-scale control with default -1 and no help. Special values and interaction with the separate bloom switches remain unverified.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1150](../../../stable-config/gameinfo.gi#L1150)) |
| Experimental | `0` (active, [L1150](../../../experimental-config/gameinfo.gi#L1150)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1325](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1325)) |

**Valve registration:** default `-1`; bounds `not declared … not declared`; flags `cheat`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-mat_viewportscale"></a>
## `ConVars/mat_viewportscale`

The captured Valve help documents this control in rendering. No additional Deadlock-specific implementation detail was established beyond the help reproduced in the reference.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0.01` (disabled, [L834](../../../stable-config/gameinfo.gi#L834)) |
| Experimental | `0.01` (disabled, [L834](../../../experimental-config/gameinfo.gi#L834)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0.01` (disabled, [L1009](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1009)) |

**Valve registration:** default `1`; bounds `0.001563 … 1`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Scale down the main viewport (to reduce GPU impact on CPU profiling)

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**UI binding** [popup_settings.xml L924](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/pak01_dir/panorama/layout/popups/popup_settings.xml#L924). Check saved and live values after changing this control.

**UI binding** [popup_settings.xml L927](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/pak01_dir/panorama/layout/popups/popup_settings.xml#L927). Check saved and live values after changing this control.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_add_views_in_pre_output"></a>
## `ConVars/r_add_views_in_pre_output`

Registered rendering control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L1302](../../../stable-config/gameinfo.gi#L1302)) |
| Experimental | `1` (active, [L1302](../../../experimental-config/gameinfo.gi#L1302)) |
| Stock gameinfo override | `1` (active, [L653](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L653)) |
| OptimizationLock pinned upstream | `1` (active, [L1477](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1477)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. Valve stock gameinfo also assigns this key; distinguish that startup override from the engine-declared default.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-r_aoproxy_cull_dist"></a>
## `ConVars/r_aoproxy_cull_dist`

The captured Valve help documents this control in scene traversal, visibility or geometry detail. No additional Deadlock-specific implementation detail was established beyond the help reproduced in the reference.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0.01` (active, [L1087](../../../stable-config/gameinfo.gi#L1087)) |
| Experimental | `0.01` (active, [L1087](../../../experimental-config/gameinfo.gi#L1087)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0.01` (active, [L1262](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1262)) |

**Valve registration:** default `12`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Distance to cull the AO proxy as a factor of size

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_arealights"></a>
## `ConVars/r_arealights`

Former Area Lights toggle. Missing from the ConVar dump, video presets and menu since 6905. The 6913 client still contains setting.r_arealights beside setting.r_citadel_shader_quality. A legacy string, migration or continued use are possible. No alias established.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L1088](../../../stable-config/gameinfo.gi#L1088)) |
| Experimental | `false` (active, [L1088](../../../experimental-config/gameinfo.gi#L1088)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1263](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1263)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Until build 6905 the video presets assigned this name in the setting.* namespace (false for presets 0-1, true for 2-3). Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for absence from the current ConVar dump. Recognition and runtime behavior remain unresolved. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/pak01_dir/cfg/video_defaults_0.txt); [evidence 4](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/pak01_dir/cfg/video_defaults_3.txt); [evidence 5](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/pak01_dir/cfg/video_defaults_0.txt); [evidence 6](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/pak01_dir/panorama/layout/popups/popup_settings.xml); [evidence 7](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/bin/win64/client_strings.txt#L44567); [evidence 8](https://github.com/SteamTracking/GameTracking-Deadlock/blob/741383d8ab9953c63d42ebff59b51ea180805e1f/DumpSource2/convars.txt#L10603).

<a id="setting-convars-r_aspectratio"></a>
## `ConVars/r_aspectratio`

Apparent aspect ratio override. The owner targets about 110 horizontal degrees at slider 90 under a 16:9 projection model. The dump supplies no angle conversion.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `2.54` (active, [L638](../../../stable-config/gameinfo.gi#L638)) |
| Experimental | `2.54` (active, [L638](../../../experimental-config/gameinfo.gi#L638)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `2.30` (active, [L825](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L825)) |

**Valve registration:** default `0`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Owner request after removing the FOV mod on 2026-10-27. Assuming fixed vertical coverage and a 16:9 horizontal reference, (16/9) × tan(55°) / tan(45°) rounds to 2.54. The owner retained it through upstream changes to 2.15 and 2.30.

**Benefits and trade-offs:** Possible horizontal squeeze and changes to HUD, ADS or crosshair presentation. The projection convention is unverified.

**Applicability and effectiveness:** The owner uses DX11. Neither a live projection measurement nor a renderer comparison is available. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** The community guide gives estimates, with no verified projection model. Its statement that there is no native slider conflicts with the captured 6913 hero camera layout. Arithmetic only. At slider 90, check a distant centered landmark after a 55-degree yaw change. See the camera test in IN-GAME-SETTINGS.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/cbb70417d7585d65097e96984e05bac52e2fae06/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi); [evidence 4](https://deadlockgame.wiki/settings/fov/); [evidence 5](https://github.com/ghempy53/deadlock-config/pull/59); [evidence 6](https://github.com/ghempy53/deadlock-config/pull/77); [evidence 7](https://github.com/ghempy53/deadlock-config/pull/84); [evidence 8](https://github.com/ghempy53/deadlock-config/pull/90); [evidence 9](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/pak01_dir/panorama/layout/popups/popup_settings.xml#L1296).

<a id="setting-convars-r_async_compute_fog"></a>
## `ConVars/r_async_compute_fog`

Candidate lighting, shadows or post-processing control inherited in the config, but absent from the pinned ConVar dump. Current registration, meaning, and effect remain unknown; absence from one dump does not establish removal.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L885](../../../stable-config/gameinfo.gi#L885)) |
| Experimental | `true` (active, [L885](../../../experimental-config/gameinfo.gi#L885)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L1060](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1060)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for absence from the current ConVar dump. Recognition and runtime behavior remain unresolved. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_character_decal_monitor_render_res"></a>
## `ConVars/r_character_decal_monitor_render_res`

Registered resolution control associated with the character decal monitor. The dump does not establish whether ordinary gameplay uses this path.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `64` (active, [L1089](../../../stable-config/gameinfo.gi#L1089)) |
| Experimental | `64` (active, [L1089](../../../experimental-config/gameinfo.gi#L1089)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `64` (active, [L1264](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1264)) |

**Valve registration:** default `512`; bounds `not declared … not declared`; flags `developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_character_decal_resolution"></a>
## `ConVars/r_character_decal_resolution`

Sets the character decal texture resolution. Very small requested resolutions may degrade character markings; the captured minimum is authoritative for declared range, not proof of allocation.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `4` (active, [L780](../../../stable-config/gameinfo.gi#L780)) |
| Experimental | `4` (active, [L780](../../../experimental-config/gameinfo.gi#L780)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `4` (active, [L955](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L955)) |

**Valve registration:** default `1024`; bounds `256 … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Resolution of character decal texture.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Outside declared bounds** 4. Rejection or clamping unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_citadel_clip_sphere_min_opacity"></a>
## `ConVars/r_citadel_clip_sphere_min_opacity`

Registered client camera clipping-opacity control. The declared default is 0.4, not the stable inline 40; exact range and effect are undocumented.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L690](../../../stable-config/gameinfo.gi#L690)) |
| Experimental | `0` (active, [L690](../../../experimental-config/gameinfo.gi#L690)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L865](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L865)) |

**Valve registration:** default `0.4`; bounds `not declared … not declared`; flags `cheat clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_citadel_depth_prepass_dynamic_objects"></a>
## `ConVars/r_citadel_depth_prepass_dynamic_objects`

Candidate rendering control inherited in the config, but absent from the pinned ConVar dump. Current registration, meaning, and effect remain unknown; absence from one dump does not establish removal.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L886](../../../stable-config/gameinfo.gi#L886)) |
| Experimental | `false` (active, [L886](../../../experimental-config/gameinfo.gi#L886)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1061](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1061)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for absence from the current ConVar dump. Recognition and runtime behavior remain unresolved. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_citadel_depthoffield_enable"></a>
## `ConVars/r_citadel_depthoffield_enable`

Citadel depth-of-field switch. The settings layout binds a separate name, r_depth_of_field.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** blocked through gameinfo.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L1090](../../../stable-config/gameinfo.gi#L1090)) |
| Experimental | `false` (active, [L1090](../../../experimental-config/gameinfo.gi#L1090)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1265](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1265)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll developmentonly gameinfo_cannot_override`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Enable/Disable Depth of Field

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Flagged gameinfo_cannot_override: this file is not an authorized override for this ConVar. Two such lines read Valve's defaults at runtime (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_citadel_disable_particle_lights"></a>
## `ConVars/r_citadel_disable_particle_lights`

Disables particle lights except where a particle renderer operation explicitly overrides that choice. It does not promise to disable every particle light.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L817](../../../stable-config/gameinfo.gi#L817)) |
| Experimental | `true` (active, [L817](../../../experimental-config/gameinfo.gi#L817)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L992](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L992)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll release`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Disable particle lights except when explicitly overriden in particle renderer ops.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Changing particle quality or scheduling can affect ability readability and effect timing as well as CPU/GPU work. No general FPS or latency benefit was measured.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Client registration is captured; it does not establish startup load order or effectiveness. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Owner probe on 2026-11-03, build 6842. Local Hideout read true, matching the request after normalization. No current or online readback.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/blob/aa3f4610b1dd6c04bc5c1c81859fc36ff0350cac/docs/research/OWNER-PROBE-2026-11-03.md).

<a id="setting-convars-r_citadel_enable_pano_world_blur"></a>
## `ConVars/r_citadel_enable_pano_world_blur`

Candidate rendering control inherited in the config, but absent from the pinned ConVar dump. Current registration, meaning, and effect remain unknown; absence from one dump does not establish removal.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L614](../../../stable-config/gameinfo.gi#L614)) |
| Experimental | `true` (active, [L614](../../../experimental-config/gameinfo.gi#L614)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L801](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L801)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for absence from the current ConVar dump. Recognition and runtime behavior remain unresolved. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_citadel_fog_quality"></a>
## `ConVars/r_citadel_fog_quality`

Sets the Citadel fog quality selector used by the captured video presets. The current dump does not enumerate quality behavior.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1091](../../../stable-config/gameinfo.gi#L1091)) |
| Experimental | `0` (active, [L1091](../../../experimental-config/gameinfo.gi#L1091)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1266](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1266)) |

**Valve registration:** default `1`; bounds `0 … 1`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Fog Quality

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**UI binding** [popup_settings.xml L986](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/pak01_dir/panorama/layout/popups/popup_settings.xml#L986). Check saved and live values after changing this control.

**[Video preset requests](../sources.json)** 0 → `0` · 1 → `0` · 2 → `1` · 3 → `1`. Startup precedence unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Captured video presets assign this same name in the setting.* namespace. Check values after startup and after changing video settings; this data does not prove unconditional last-writer precedence. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/pak01_dir/cfg/video_defaults_0.txt); [evidence 4](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/pak01_dir/cfg/video_defaults_3.txt).

<a id="setting-convars-r_citadel_fsr_enable_mip_bias"></a>
## `ConVars/r_citadel_fsr_enable_mip_bias`

Applies a negative mip bias while rendering with FSR. Its effect depends on the chosen upscaling path, not just the presence of the line.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L1092](../../../stable-config/gameinfo.gi#L1092)) |
| Experimental | `false` (active, [L1092](../../../experimental-config/gameinfo.gi#L1092)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1267](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1267)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Apply negative mip bias when rendering with FSR.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_citadel_glow_health_bar_debug"></a>
## `ConVars/r_citadel_glow_health_bar_debug`

Registered rendering control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L887](../../../stable-config/gameinfo.gi#L887)) |
| Experimental | `false` (active, [L887](../../../experimental-config/gameinfo.gi#L887)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1062](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1062)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `cheat clientdll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_citadel_gpu_culling"></a>
## `ConVars/r_citadel_gpu_culling`

Selects Citadel GPU culling. The request matches the registered default.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** blocked through gameinfo.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L851](../../../stable-config/gameinfo.gi#L851)) |
| Experimental | `true` (active, [L851](../../../experimental-config/gameinfo.gi#L851)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L1026](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1026)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat clientdll developmentonly gameinfo_cannot_override menubar_item`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Citadel/Graphics/GPU Culling

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Flagged gameinfo_cannot_override: this file is not an authorized override for this ConVar. Two such lines read Valve's defaults at runtime (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_citadel_gpu_culling_two_pass"></a>
## `ConVars/r_citadel_gpu_culling_two_pass`

Selects two-pass GPU culling. The upstream frame-time comment has no corroborating measurements here.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (disabled, [L977](../../../stable-config/gameinfo.gi#L977)) |
| Experimental | `false` (disabled, [L977](../../../experimental-config/gameinfo.gi#L977)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (disabled, [L1152](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1152)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat clientdll developmentonly gameinfo_cannot_override menubar_item`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Citadel/Graphics/GPU Culling (Two Pass)

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Flagged gameinfo_cannot_override: this file is not an authorized override for this ConVar. Two such lines read Valve's defaults at runtime (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_citadel_gpu_preview_denoise_passes"></a>
## `ConVars/r_citadel_gpu_preview_denoise_passes`

Registered rendering control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L888](../../../stable-config/gameinfo.gi#L888)) |
| Experimental | `0` (active, [L888](../../../experimental-config/gameinfo.gi#L888)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1063](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1063)) |

**Valve registration:** default `3`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_citadel_npr_force_solid_outline"></a>
## `ConVars/r_citadel_npr_force_solid_outline`

Candidate rendering control inherited in the config, but absent from the pinned ConVar dump. Current registration, meaning, and effect remain unknown; absence from one dump does not establish removal.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (disabled, [L978](../../../stable-config/gameinfo.gi#L978)) |
| Experimental | `false` (disabled, [L978](../../../experimental-config/gameinfo.gi#L978)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (disabled, [L1153](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1153)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for absence from the current ConVar dump. Recognition and runtime behavior remain unresolved. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_citadel_npr_outlines"></a>
## `ConVars/r_citadel_npr_outlines`

Controls NPR outlines.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (disabled, [L979](../../../stable-config/gameinfo.gi#L979)) |
| Experimental | `false` (disabled, [L979](../../../experimental-config/gameinfo.gi#L979)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (disabled, [L1154](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1154)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat clientdll developmentonly gameinfo_cannot_override`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Enable/Disable NPR Outlines

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Flagged gameinfo_cannot_override: this file is not an authorized override for this ConVar. Two such lines read Valve's defaults at runtime (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_citadel_npr_outlines_max_dist"></a>
## `ConVars/r_citadel_npr_outlines_max_dist`

Sets maximum NPR outline distance.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (disabled, [L980](../../../stable-config/gameinfo.gi#L980)) |
| Experimental | `1` (disabled, [L980](../../../experimental-config/gameinfo.gi#L980)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (disabled, [L1155](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1155)) |

**Valve registration:** default `1000`; bounds `0 … not declared`; flags `cheat clientdll developmentonly gameinfo_cannot_override`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Maximum distance at which NPR outlines are rendered

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Flagged gameinfo_cannot_override: this file is not an authorized override for this ConVar. Two such lines read Valve's defaults at runtime (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_citadel_screenspace_particles_full_res"></a>
## `ConVars/r_citadel_screenspace_particles_full_res`

Candidate particle rendering or simulation scheduling control inherited in the config, but absent from the pinned ConVar dump. Current registration, meaning, and effect remain unknown; absence from one dump does not establish removal.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L818](../../../stable-config/gameinfo.gi#L818)) |
| Experimental | `true` (active, [L818](../../../experimental-config/gameinfo.gi#L818)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L993](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L993)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Changing particle quality or scheduling can affect ability readability and effect timing as well as CPU/GPU work. No general FPS or latency benefit was measured.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for absence from the current ConVar dump. Recognition and runtime behavior remain unresolved. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_citadel_selection_outline2_alpha"></a>
## `ConVars/r_citadel_selection_outline2_alpha`

Sets selection outline alpha.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0.2` (disabled, [L981](../../../stable-config/gameinfo.gi#L981)) |
| Experimental | `0.2` (disabled, [L981](../../../experimental-config/gameinfo.gi#L981)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0.2` (disabled, [L1156](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1156)) |

**Valve registration:** default `0.8`; bounds `not declared … not declared`; flags `cheat clientdll gameinfo_cannot_override`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Selection Outline Alpha

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Flagged gameinfo_cannot_override: this file is not an authorized override for this ConVar. Two such lines read Valve's defaults at runtime (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_citadel_shader_quality"></a>
## `ConVars/r_citadel_shader_quality`

Valve's shader quality level: 0 low, 1 medium, 2 high (help: area lights, cubemaps on rough surfaces). Registered at build 6905 with default 2 and range 0-2; from that build Valve's video presets 0-3 write 0, 1, 2, 2 here where they previously wrote r_arealights and shaderquality.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1143](../../../stable-config/gameinfo.gi#L1143)) |
| Experimental | `0` (active, [L1143](../../../experimental-config/gameinfo.gi#L1143)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1318](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1318)) |

**Valve registration:** default `2`; bounds `0 … 2`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Shader quality: 0 = low, 1 = medium, 2 = high (area lights, cubemaps on rough surfaces)

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**UI binding** [popup_settings.xml L962](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/pak01_dir/panorama/layout/popups/popup_settings.xml#L962). Check saved and live values after changing this control.

**[Video preset requests](../sources.json)** 0 → `0` · 1 → `1` · 2 → `2` · 3 → `2`. Startup precedence unverified.

**Why retained / provenance:** OptimizationLock 4.2 (5b2cb63) added 0 in its misc testing block, calling the ConVar re-added; both configs took it in the 4.2 sync on 2026-12-12. 0 is the value Valve's lowest preset uses. The stable inline default 0 tag is upstream's and wrong: the dump declares 2.

**Benefits and trade-offs:** Lighting and rough-surface reflections may change with quality. No individual pass or GPU saving was isolated. The former Area Lights control disappeared from the menu, but a client string remains.

**Applicability and effectiveness:** Shader detail binds Low, Med and High to 0, 1 and 2. The owner observed a visual response. This does not establish a live readback or startup precedence. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for registration, menu binding and preset values. Cost and gameinfo control remain open. The owner reported satisfactory lighting at Low on 6913 on December 12. The menu change affected the rendered result. No console readback, saved-value comparison or frame-time capture was reported.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/3829767a256503c70fdf41994157fa328d31fd8f/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/pak01_dir/cfg/video_defaults_0.txt); [evidence 4](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/pak01_dir/cfg/video_defaults_3.txt); [evidence 5](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/pak01_dir/panorama/layout/popups/popup_settings.xml); [evidence 6](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/resource/localization/citadel_main/citadel_main_english.txt); [evidence 7](https://github.com/ghempy53/deadlock-config/pull/115); [evidence 8](https://github.com/ghempy53/deadlock-config/pull/116).

<a id="setting-convars-r_citadel_shadow_caching"></a>
## `ConVars/r_citadel_shadow_caching`

Registered lighting, shadows or post-processing control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L743](../../../stable-config/gameinfo.gi#L743)) |
| Experimental | `true` (active, [L743](../../../experimental-config/gameinfo.gi#L743)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L918](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L918)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_citadel_shadow_quality"></a>
## `ConVars/r_citadel_shadow_quality`

Selects shadow quality used in video presets. The declared default is 1; a menu or saved setting can supply another requested value.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L744](../../../stable-config/gameinfo.gi#L744)) |
| Experimental | `0` (active, [L744](../../../experimental-config/gameinfo.gi#L744)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L919](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L919)) |

**Valve registration:** default `1`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Shadow Quality

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**UI binding** [popup_settings.xml L978](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/pak01_dir/panorama/layout/popups/popup_settings.xml#L978). Check saved and live values after changing this control.

**[Video preset requests](../sources.json)** 0 → `0` · 1 → `1` · 2 → `2` · 3 → `3`. Startup precedence unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Captured video presets assign this same name in the setting.* namespace. Check values after startup and after changing video settings; this data does not prove unconditional last-writer precedence. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/pak01_dir/cfg/video_defaults_0.txt); [evidence 4](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/pak01_dir/cfg/video_defaults_3.txt).

<a id="setting-convars-r_citadel_shadowdb"></a>
## `ConVars/r_citadel_shadowdb`

Registered lighting, shadows or post-processing control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `8` (active, [L1093](../../../stable-config/gameinfo.gi#L1093)) |
| Experimental | `8` (active, [L1093](../../../experimental-config/gameinfo.gi#L1093)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `8` (active, [L1268](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1268)) |

**Valve registration:** default `2048`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_citadel_ssao_denoise_passes"></a>
## `ConVars/r_citadel_ssao_denoise_passes`

Candidate lighting, shadows or post-processing control inherited in the config, but absent from the pinned ConVar dump. Current registration, meaning, and effect remain unknown; absence from one dump does not establish removal.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1094](../../../stable-config/gameinfo.gi#L1094)) |
| Experimental | `0` (active, [L1094](../../../experimental-config/gameinfo.gi#L1094)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1269](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1269)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for absence from the current ConVar dump. Recognition and runtime behavior remain unresolved. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_citadel_ssao_quality"></a>
## `ConVars/r_citadel_ssao_quality`

Registered AO quality selector also present in video presets. Exact quality-level implementation is not documented by this dump.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L753](../../../stable-config/gameinfo.gi#L753)) |
| Experimental | `0` (active, [L753](../../../experimental-config/gameinfo.gi#L753)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L928](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L928)) |

**Valve registration:** default `3`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**UI binding** [popup_settings.xml L969](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/pak01_dir/panorama/layout/popups/popup_settings.xml#L969). Check saved and live values after changing this control.

**[Video preset requests](../sources.json)** 0 → `0` · 1 → `0` · 2 → `3` · 3 → `4`. Startup precedence unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Captured video presets assign this same name in the setting.* namespace. Check values after startup and after changing video settings; this data does not prove unconditional last-writer precedence. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/pak01_dir/cfg/video_defaults_0.txt); [evidence 4](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/pak01_dir/cfg/video_defaults_3.txt).

<a id="setting-convars-r_citadel_ssao_radius"></a>
## `ConVars/r_citadel_ssao_radius`

Candidate lighting, shadows or post-processing control inherited in the config, but absent from the pinned ConVar dump. Current registration, meaning, and effect remain unknown; absence from one dump does not establish removal.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1095](../../../stable-config/gameinfo.gi#L1095)) |
| Experimental | `0` (active, [L1095](../../../experimental-config/gameinfo.gi#L1095)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1270](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1270)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for absence from the current ConVar dump. Recognition and runtime behavior remain unresolved. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_citadel_ssao_thin_occluder_compensation"></a>
## `ConVars/r_citadel_ssao_thin_occluder_compensation`

Candidate lighting, shadows or post-processing control inherited in the config, but absent from the pinned ConVar dump. Current registration, meaning, and effect remain unknown; absence from one dump does not establish removal.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L754](../../../stable-config/gameinfo.gi#L754)) |
| Experimental | `0` (active, [L754](../../../experimental-config/gameinfo.gi#L754)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L929](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L929)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for absence from the current ConVar dump. Recognition and runtime behavior remain unresolved. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_citadel_sun_shadow_slope_scale_depth_bias"></a>
## `ConVars/r_citadel_sun_shadow_slope_scale_depth_bias`

Registered lighting, shadows or post-processing control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L755](../../../stable-config/gameinfo.gi#L755)) |
| Experimental | `0` (active, [L755](../../../experimental-config/gameinfo.gi#L755)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L930](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L930)) |

**Valve registration:** default `3.54`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_dashboard_render_quality"></a>
## `ConVars/r_dashboard_render_quality`

Registered dashboard quality selector also present in video presets. The dump declares a boolean default, so a general numeric quality scale is not established.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L730](../../../stable-config/gameinfo.gi#L730)) |
| Experimental | `1` (active, [L730](../../../experimental-config/gameinfo.gi#L730)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L905](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L905)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly snapshot_ignored`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**[Video preset requests](../sources.json)** 0 → `0` · 1 → `0` · 2 → `1` · 3 → `1`. Startup precedence unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Captured video presets assign this same name in the setting.* namespace. Check values after startup and after changing video settings; this data does not prove unconditional last-writer precedence. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/pak01_dir/cfg/video_defaults_0.txt); [evidence 4](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/pak01_dir/cfg/video_defaults_3.txt).

<a id="setting-convars-r_decals"></a>
## `ConVars/r_decals`

Registered decal count control replicated between game and client. It is intentionally commented in this file; server ownership and zero semantics require checking.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (disabled, [L1013](../../../stable-config/gameinfo.gi#L1013)) |
| Experimental | `1` (disabled, [L1013](../../../experimental-config/gameinfo.gi#L1013)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (disabled, [L1188](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1188)) |

**Valve registration:** default `2048`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly gamedll replicated`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Replicated: server authority may replace a local request online; startup assignment does not prove online value. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_decals_default_fade_duration"></a>
## `ConVars/r_decals_default_fade_duration`

Registered default decal fade-duration control, replicated between game and client. The dump does not specify units in its help.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (disabled, [L1014](../../../stable-config/gameinfo.gi#L1014)) |
| Experimental | `1` (disabled, [L1014](../../../experimental-config/gameinfo.gi#L1014)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (disabled, [L1189](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1189)) |

**Valve registration:** default `3`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly gamedll replicated`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Replicated: server authority may replace a local request online; startup assignment does not prove online value. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_depth_of_field"></a>
## `ConVars/r_depth_of_field`

Registered depth-of-field switch used in the captured video presets; it is separate from the blocked Citadel-specific depth-of-field switch.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L781](../../../stable-config/gameinfo.gi#L781)) |
| Experimental | `0` (active, [L781](../../../experimental-config/gameinfo.gi#L781)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L956](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L956)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**UI binding** [popup_settings.xml L1008](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/pak01_dir/panorama/layout/popups/popup_settings.xml#L1008). Check saved and live values after changing this control.

**[Video preset requests](../sources.json)** 0 → `false` · 1 → `false` · 2 → `true` · 3 → `true`. Startup precedence unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Captured video presets assign this same name in the setting.* namespace. Check values after startup and after changing video settings; this data does not prove unconditional last-writer precedence. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/pak01_dir/cfg/video_defaults_0.txt); [evidence 4](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/pak01_dir/cfg/video_defaults_3.txt).

<a id="setting-convars-r_distancefield_enable"></a>
## `ConVars/r_distancefield_enable`

Enables distance-field rendering. This switch does not document every dependent shading feature or a measured cost.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L756](../../../stable-config/gameinfo.gi#L756)) |
| Experimental | `1` (active, [L756](../../../experimental-config/gameinfo.gi#L756)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L931](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L931)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Graphics/Enable Distance Field rendering

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_dopixelvisibility"></a>
## `ConVars/r_dopixelvisibility`

Registered visibility switch. Upstream warns about invisible boxes; the precise algorithm is undocumented here.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (disabled, [L982](../../../stable-config/gameinfo.gi#L982)) |
| Experimental | `0` (disabled, [L982](../../../experimental-config/gameinfo.gi#L982)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (disabled, [L1157](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1157)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_draw3dskybox"></a>
## `ConVars/r_draw3dskybox`

Registered 3D-skybox switch. A verified gameplay-specific effect or cost was not found in the help.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (disabled, [L983](../../../stable-config/gameinfo.gi#L983)) |
| Experimental | `0` (disabled, [L983](../../../experimental-config/gameinfo.gi#L983)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (disabled, [L1158](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1158)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_draw_first_tri_only"></a>
## `ConVars/r_draw_first_tri_only`

Registered rendering control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (disabled, [L984](../../../stable-config/gameinfo.gi#L984)) |
| Experimental | `true` (disabled, [L984](../../../experimental-config/gameinfo.gi#L984)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (disabled, [L1159](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1159)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `cheat`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_draw_instances"></a>
## `ConVars/r_draw_instances`

Registered rendering control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (disabled, [L985](../../../stable-config/gameinfo.gi#L985)) |
| Experimental | `0` (disabled, [L985](../../../experimental-config/gameinfo.gi#L985)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (disabled, [L1160](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1160)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_draw_overlays"></a>
## `ConVars/r_draw_overlays`

Candidate rendering control inherited in the config, but absent from the pinned ConVar dump. Current registration, meaning, and effect remain unknown; absence from one dump does not establish removal.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (disabled, [L986](../../../stable-config/gameinfo.gi#L986)) |
| Experimental | `0` (disabled, [L986](../../../experimental-config/gameinfo.gi#L986)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (disabled, [L1161](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1161)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for absence from the current ConVar dump. Recognition and runtime behavior remain unresolved. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_draw_particle_children_with_parents"></a>
## `ConVars/r_draw_particle_children_with_parents`

Controls whether particle children draw with their parents: -1 uses gameinfo, 0 selects no, and 1 selects yes. It is not a generic switch for removing decorative children.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L819](../../../stable-config/gameinfo.gi#L819)) |
| Experimental | `1` (active, [L819](../../../experimental-config/gameinfo.gi#L819)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L994](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L994)) |

**Valve registration:** default `-1`; bounds `not declared … not declared`; flags `cheat`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Draw particle children with parents (-1=use gameinfo, 0=no, 1=yes)

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Changing particle quality or scheduling can affect ability readability and effect timing as well as CPU/GPU work. No general FPS or latency benefit was measured.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_drawdecals"></a>
## `ConVars/r_drawdecals`

Enables decal rendering. Disabling decals can remove gameplay indicators; the retained commented tweak has no effect by itself.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (disabled, [L987](../../../stable-config/gameinfo.gi#L987)) |
| Experimental | `1` (disabled, [L987](../../../experimental-config/gameinfo.gi#L987)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (disabled, [L1162](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1162)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Set to render decals

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_drawropes"></a>
## `ConVars/r_drawropes`

Registered client rope-rendering switch with no help; it must not be assumed to affect every traversal or ability cable.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L889](../../../stable-config/gameinfo.gi#L889)) |
| Experimental | `false` (active, [L889](../../../experimental-config/gameinfo.gi#L889)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1064](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1064)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat clientdll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_drawskybox"></a>
## `ConVars/r_drawskybox`

Enables the 2D skybox.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (disabled, [L988](../../../stable-config/gameinfo.gi#L988)) |
| Experimental | `true` (disabled, [L988](../../../experimental-config/gameinfo.gi#L988)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (disabled, [L1163](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1163)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat gameinfo_cannot_override`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Render the 2d skybox.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Flagged gameinfo_cannot_override: this file is not an authorized override for this ConVar. Two such lines read Valve's defaults at runtime (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_drawtracers"></a>
## `ConVars/r_drawtracers`

Registered rendering control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (disabled, [L989](../../../stable-config/gameinfo.gi#L989)) |
| Experimental | `0` (disabled, [L989](../../../experimental-config/gameinfo.gi#L989)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (disabled, [L1164](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1164)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat clientdll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_drawtracers_firstperson"></a>
## `ConVars/r_drawtracers_firstperson`

Toggles first-person weapon tracer visibility. It is archived, so persisted user settings can also matter.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L890](../../../stable-config/gameinfo.gi#L890)) |
| Experimental | `false` (active, [L890](../../../experimental-config/gameinfo.gi#L890)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1065](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1065)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `archive clientdll release`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Toggle visibility of first person weapon tracers

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Client registration is captured; it does not establish startup load order or effectiveness. A saved value may supersede the file. Five archive names matched saved values on one profile (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Check launch options and persistence separately. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_drawviewmodel"></a>
## `ConVars/r_drawviewmodel`

Enables viewmodel rendering. This does not change the world model or establish the effect on every hero.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L891](../../../stable-config/gameinfo.gi#L891)) |
| Experimental | `false` (active, [L891](../../../experimental-config/gameinfo.gi#L891)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1066](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1066)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat clientdll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Render view model

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_dx11_software_cmd_lists"></a>
## `ConVars/r_dx11_software_cmd_lists`

Enables software command lists for DX11 instead of deferred contexts. This explicitly targets DX11.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (disabled, [L990](../../../stable-config/gameinfo.gi#L990)) |
| Experimental | `0` (disabled, [L990](../../../experimental-config/gameinfo.gi#L990)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (disabled, [L1165](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1165)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Enable Software Command lists for DX11 (Avoid using deferred contexts)

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** DX11-specific by Valve help. This audit did not compare command-list behavior or Vulkan applicability. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_effects_bloom"></a>
## `ConVars/r_effects_bloom`

Registered bloom-effect switch used by the captured video presets; its exact relation to post-process bloom is undocumented.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L782](../../../stable-config/gameinfo.gi#L782)) |
| Experimental | `0` (active, [L782](../../../experimental-config/gameinfo.gi#L782)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L957](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L957)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**UI binding** [popup_settings.xml L1002](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/pak01_dir/panorama/layout/popups/popup_settings.xml#L1002). Check saved and live values after changing this control.

**[Video preset requests](../sources.json)** 0 → `false` · 1 → `false` · 2 → `true` · 3 → `true`. Startup precedence unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Captured video presets assign this same name in the setting.* namespace. Check values after startup and after changing video settings; this data does not prove unconditional last-writer precedence. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/pak01_dir/cfg/video_defaults_0.txt); [evidence 4](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/pak01_dir/cfg/video_defaults_3.txt).

<a id="setting-convars-r_enable_cubemap_fog"></a>
## `ConVars/r_enable_cubemap_fog`

Enables cubemap fog.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** blocked through gameinfo.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L1096](../../../stable-config/gameinfo.gi#L1096)) |
| Experimental | `false` (active, [L1096](../../../experimental-config/gameinfo.gi#L1096)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1271](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1271)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat clientdll developmentonly gameinfo_cannot_override menubar_item`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Citadel/Graphics/Fog/Enable Cubemap Fog

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Flagged gameinfo_cannot_override: this file is not an authorized override for this ConVar. Two such lines read Valve's defaults at runtime (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_enable_gradient_fog"></a>
## `ConVars/r_enable_gradient_fog`

Enables gradient fog.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** blocked through gameinfo.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L1097](../../../stable-config/gameinfo.gi#L1097)) |
| Experimental | `false` (active, [L1097](../../../experimental-config/gameinfo.gi#L1097)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1272](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1272)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat clientdll developmentonly gameinfo_cannot_override menubar_item`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Citadel/Graphics/Fog/Enable Gradient Fog

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Flagged gameinfo_cannot_override: this file is not an authorized override for this ConVar. Two such lines read Valve's defaults at runtime (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_enable_rigid_animation"></a>
## `ConVars/r_enable_rigid_animation`

Registered rigid-animation switch with no detailed help.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L892](../../../stable-config/gameinfo.gi#L892)) |
| Experimental | `false` (active, [L892](../../../experimental-config/gameinfo.gi#L892)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1067](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1067)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested false already matches the declared default. It does not establish an additional animation optimization.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_enable_volume_fog"></a>
## `ConVars/r_enable_volume_fog`

Enables volume fog.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** blocked through gameinfo.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L1098](../../../stable-config/gameinfo.gi#L1098)) |
| Experimental | `false` (active, [L1098](../../../experimental-config/gameinfo.gi#L1098)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1273](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1273)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat clientdll developmentonly gameinfo_cannot_override menubar_item`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Citadel/Graphics/Fog/Enable Volume Fog

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Flagged gameinfo_cannot_override: this file is not an authorized override for this ConVar. Two such lines read Valve's defaults at runtime (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_extra_render_frames"></a>
## `ConVars/r_extra_render_frames`

Registered rendering control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (disabled, [L991](../../../stable-config/gameinfo.gi#L991)) |
| Experimental | `1` (disabled, [L991](../../../experimental-config/gameinfo.gi#L991)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (disabled, [L1166](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1166)) |

**Valve registration:** default `0`; bounds `not declared … not declared`; flags `cheat`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_fallback_texture_lod_scale"></a>
## `ConVars/r_fallback_texture_lod_scale`

Scales requested texture size for geometry lacking precomputed UV density.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `8` (disabled, [L1031](../../../stable-config/gameinfo.gi#L1031)) |
| Experimental | `8` (disabled, [L1031](../../../experimental-config/gameinfo.gi#L1031)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `8` (disabled, [L1206](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1206)) |

**Valve registration:** default `2`; bounds `not declared … not declared`; flags `cheat gameinfo_cannot_override`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Scale factor for requested texture size (texture streaming) - used for geo that doesn't have a precomputed UV density measure

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Texture detail, sampling quality, memory pressure, and streaming I/O can trade against each other. Neither a larger pool nor coarser mips proves an FPS improvement; these are not guaranteed to be GPU-only costs.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Flagged gameinfo_cannot_override: this file is not an authorized override for this ConVar. Two such lines read Valve's defaults at runtime (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_farz"></a>
## `ConVars/r_farz`

Overrides the far clipping plane; -1 uses env_fog_controller. Closer clipping can remove distant geometry rather than merely reduce detail.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `6800` (active, [L623](../../../stable-config/gameinfo.gi#L623)) |
| Experimental | `6800` (active, [L623](../../../experimental-config/gameinfo.gi#L623)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `6800` (active, [L810](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L810)) |

**Valve registration:** default `-1`; bounds `not declared … not declared`; flags `cheat clientdll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Override the far clipping plane. -1 means to use the value in env_fog_controller.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. OptimizationLock 3.8 lowered it from 7000 to 6800 without a stated reason; both configs take 6800 with the 3.8 sync. Upstream comments record intended rationale, not evidence that the setting improves this repository.

**Benefits and trade-offs:** A nearer clip plane can make distant buildings or players pop in rather than merely reduce detail. Any frame-time gain from 7000 to 6800 is unmeasured. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Owner probe on 2026-11-03, build 6842. Local Hideout read 6800, matching the request after normalization. No current or online readback.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/69a665c27524040072e66f7b7b4afdc57c6b320e/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/Sqooky/OptimizationLock/commit/01992b4ddd1b0dd2ff493770da2246f1e46dac05); [evidence 4](https://github.com/ghempy53/deadlock-config/blob/aa3f4610b1dd6c04bc5c1c81859fc36ff0350cac/docs/research/OWNER-PROBE-2026-11-03.md).

<a id="setting-convars-r_force_zprepass"></a>
## `ConVars/r_force_zprepass`

Candidate rendering control inherited in the config, but absent from the pinned ConVar dump. Current registration, meaning, and effect remain unknown; absence from one dump does not establish removal.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (disabled, [L846](../../../stable-config/gameinfo.gi#L846)) |
| Experimental | `0` (disabled, [L846](../../../experimental-config/gameinfo.gi#L846)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (disabled, [L1021](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1021)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for absence from the current ConVar dump. Recognition and runtime behavior remain unresolved. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_frame_sync_enable"></a>
## `ConVars/r_frame_sync_enable`

Registered rendering control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (disabled, [L992](../../../stable-config/gameinfo.gi#L992)) |
| Experimental | `false` (disabled, [L992](../../../experimental-config/gameinfo.gi#L992)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (disabled, [L1167](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1167)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_grass_end_fade"></a>
## `ConVars/r_grass_end_fade`

Appears to set the end of grass fading. The dump has no units/help and declares 3000, not the stable inline 300.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L907](../../../stable-config/gameinfo.gi#L907)) |
| Experimental | `0` (active, [L907](../../../experimental-config/gameinfo.gi#L907)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1082](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1082)) |

**Valve registration:** default `3000`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_grass_quality"></a>
## `ConVars/r_grass_quality`

Sets grass quality: 0 off, 1 low, 2 medium, 3 high, 4 ultra.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L908](../../../stable-config/gameinfo.gi#L908)) |
| Experimental | `0` (active, [L908](../../../experimental-config/gameinfo.gi#L908)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1083](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1083)) |

**Valve registration:** default `2`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** 0 = Off, 1 = Low, 2 = Med, 3 = high, 4 = ultra

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_grass_start_fade"></a>
## `ConVars/r_grass_start_fade`

Appears to set the start of grass fading. The dump has no units/help and declares 2000, not the stable inline 0.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L909](../../../stable-config/gameinfo.gi#L909)) |
| Experimental | `0` (active, [L909](../../../experimental-config/gameinfo.gi#L909)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1084](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1084)) |

**Valve registration:** default `2000`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_hair_ao"></a>
## `ConVars/r_hair_ao`

Registered rendering control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L893](../../../stable-config/gameinfo.gi#L893)) |
| Experimental | `0` (active, [L893](../../../experimental-config/gameinfo.gi#L893)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1068](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1068)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_hair_indirect_transmittance"></a>
## `ConVars/r_hair_indirect_transmittance`

Registered rendering control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L1099](../../../stable-config/gameinfo.gi#L1099)) |
| Experimental | `false` (active, [L1099](../../../experimental-config/gameinfo.gi#L1099)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1274](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1274)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_hair_shadowtile"></a>
## `ConVars/r_hair_shadowtile`

Registered lighting, shadows or post-processing control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L1100](../../../stable-config/gameinfo.gi#L1100)) |
| Experimental | `false` (active, [L1100](../../../experimental-config/gameinfo.gi#L1100)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1275](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1275)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_haircull_percent"></a>
## `ConVars/r_haircull_percent`

Registered scene traversal, visibility or geometry detail control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `100` (active, [L1101](../../../stable-config/gameinfo.gi#L1101)) |
| Experimental | `100` (active, [L1101](../../../experimental-config/gameinfo.gi#L1101)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `100` (active, [L1276](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1276)) |

**Valve registration:** default `-1`; bounds `not declared … not declared`; flags `cheat developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_impacts_alt_orientation"></a>
## `ConVars/r_impacts_alt_orientation`

Registered rendering control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L1102](../../../stable-config/gameinfo.gi#L1102)) |
| Experimental | `false` (active, [L1102](../../../experimental-config/gameinfo.gi#L1102)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1277](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1277)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_late_particle_job_sync"></a>
## `ConVars/r_late_particle_job_sync`

Registered particle synchronization switch. The dump does not describe how it changes overlap, waits, or effect timing.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L1103](../../../stable-config/gameinfo.gi#L1103)) |
| Experimental | `1` (active, [L1103](../../../experimental-config/gameinfo.gi#L1103)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L1278](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1278)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Changing particle quality or scheduling can affect ability readability and effect timing as well as CPU/GPU work. No general FPS or latency benefit was measured.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_light_flickering_enabled"></a>
## `ConVars/r_light_flickering_enabled`

Registered replicated light-flicker switch. Its presence in a local file does not establish authority over an online server.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (disabled, [L1012](../../../stable-config/gameinfo.gi#L1012)) |
| Experimental | `0` (disabled, [L1012](../../../experimental-config/gameinfo.gi#L1012)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (disabled, [L1187](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1187)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly gamedll replicated`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Replicated: server authority may replace a local request online; startup assignment does not prove online value. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_lightmap_bicubic_filtering"></a>
## `ConVars/r_lightmap_bicubic_filtering`

Candidate texture streaming, sampling or lightmap resources control inherited in the config, but absent from the pinned ConVar dump. Current registration, meaning, and effect remain unknown; absence from one dump does not establish removal.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L757](../../../stable-config/gameinfo.gi#L757)) |
| Experimental | `1` (active, [L757](../../../experimental-config/gameinfo.gi#L757)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L932](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L932)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Texture detail, sampling quality, memory pressure, and streaming I/O can trade against each other. Neither a larger pool nor coarser mips proves an FPS improvement; these are not guaranteed to be GPU-only costs.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for absence from the current ConVar dump. Recognition and runtime behavior remain unresolved. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_lightmap_size"></a>
## `ConVars/r_lightmap_size`

Sets the maximum lightmap resolution. It does not directly state the resolution of every baked lighting texture.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `2048` (active, [L758](../../../stable-config/gameinfo.gi#L758)) |
| Experimental | `2048` (active, [L758](../../../experimental-config/gameinfo.gi#L758)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `2048` (active, [L933](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L933)) |

**Valve registration:** default `65536`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Maximum lightmap resolution.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Texture detail, sampling quality, memory pressure, and streaming I/O can trade against each other. Neither a larger pool nor coarser mips proves an FPS improvement; these are not guaranteed to be GPU-only costs.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_lightmap_size_directional_irradiance"></a>
## `ConVars/r_lightmap_size_directional_irradiance`

Sets a separate maximum for directional-irradiance lightmaps; -1 follows r_lightmap_size. The special meaning of zero is not documented in the help.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L759](../../../stable-config/gameinfo.gi#L759)) |
| Experimental | `0` (active, [L759](../../../experimental-config/gameinfo.gi#L759)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L934](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L934)) |

**Valve registration:** default `-1`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Maximum lightmap resolution for directional_irradiance channel. -1 = use value of r_lightmap_size

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Texture detail, sampling quality, memory pressure, and streaming I/O can trade against each other. Neither a larger pool nor coarser mips proves an FPS improvement; these are not guaranteed to be GPU-only costs.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_limit_particle_job_duration"></a>
## `ConVars/r_limit_particle_job_duration`

Registered switch whose name suggests a particle-job time limit. The duration, scheduling policy, and visual consequences are not described by Valve help.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L820](../../../stable-config/gameinfo.gi#L820)) |
| Experimental | `true` (active, [L820](../../../experimental-config/gameinfo.gi#L820)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L995](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L995)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Changing particle quality or scheduling can affect ability readability and effect timing as well as CPU/GPU work. No general FPS or latency benefit was measured.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/blob/195eb8a472fd29cc1cd53aec2ca2270fc8a0c88b/docs/TESTED-CHANGES.md).

<a id="setting-convars-r_low_latency"></a>
## `ConVars/r_low_latency`

Selects NVIDIA Low Latency or AMD Anti-Lag 2: 0 off, 1 on, 2 NVIDIA-only on plus boost. Exact device support and interactions with frame limits require measurement.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (disabled, [L867](../../../stable-config/gameinfo.gi#L867)) |
| Experimental | `0` (disabled, [L867](../../../experimental-config/gameinfo.gi#L867)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (disabled, [L1042](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1042)) |

**Valve registration:** default `1`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** NVIDIA Low Latency/AMD Anti-Lag 2 (0 = off, 1 = on, 2 = NV-only, on + boost)

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**UI binding** [popup_settings.xml L1023](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/pak01_dir/panorama/layout/popups/popup_settings.xml#L1023). Check saved and live values after changing this control.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_mapextents"></a>
## `ConVars/r_mapextents`

Sets the maximum map dimension used to determine the far clipping plane. Interaction with r_farz is not established here.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `6800` (active, [L624](../../../stable-config/gameinfo.gi#L624)) |
| Experimental | `6800` (active, [L624](../../../experimental-config/gameinfo.gi#L624)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `6800` (active, [L811](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L811)) |

**Valve registration:** default `16384`; bounds `not declared … not declared`; flags `cheat clientdll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Set the max dimension for the map.  This determines the far clipping plane

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. OptimizationLock 3.8 lowered it from 7000 to 6800 without a stated reason; both configs take 6800 with the 3.8 sync. Upstream comments record intended rationale, not evidence that the setting improves this repository.

**Benefits and trade-offs:** A nearer clip plane can make distant buildings or players pop in rather than merely reduce detail. Any frame-time gain from 7000 to 6800 is unmeasured. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static file, dump and upstream review only (2026-11-02 sync). No in-game test or measured FPS/latency result.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/69a665c27524040072e66f7b7b4afdc57c6b320e/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/Sqooky/OptimizationLock/commit/01992b4ddd1b0dd2ff493770da2246f1e46dac05).

<a id="setting-convars-r_max_portal_render_targets"></a>
## `ConVars/r_max_portal_render_targets`

Registered portal render-target limit. The captured default is 2, not the stable inline 0; zero semantics and exact Doorman behavior remain unverified.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `2` (active, [L894](../../../stable-config/gameinfo.gi#L894)) |
| Experimental | `2` (active, [L894](../../../experimental-config/gameinfo.gi#L894)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `2` (active, [L1069](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1069)) |

**Valve registration:** default `2`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_monitor_3dskybox"></a>
## `ConVars/r_monitor_3dskybox`

Registered rendering control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1104](../../../stable-config/gameinfo.gi#L1104)) |
| Experimental | `0` (active, [L1104](../../../experimental-config/gameinfo.gi#L1104)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1279](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1279)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_morphing_enabled"></a>
## `ConVars/r_morphing_enabled`

Name suggests enabling morph deformation; there is no detailed Valve help in the pinned dump.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L1105](../../../stable-config/gameinfo.gi#L1105)) |
| Experimental | `false` (active, [L1105](../../../experimental-config/gameinfo.gi#L1105)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1280](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1280)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested false could suppress deformation if the path runs. Visual or performance effects are unverified and cheat flagged.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_multiscattering"></a>
## `ConVars/r_multiscattering`

Candidate rendering control inherited in the config, but absent from the pinned ConVar dump. Current registration, meaning, and effect remain unknown; absence from one dump does not establish removal.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L760](../../../stable-config/gameinfo.gi#L760)) |
| Experimental | `1` (active, [L760](../../../experimental-config/gameinfo.gi#L760)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L935](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L935)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for absence from the current ConVar dump. Recognition and runtime behavior remain unresolved. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_opaque"></a>
## `ConVars/r_opaque`

Candidate rendering control inherited in the config, but absent from the pinned ConVar dump. Current registration, meaning, and effect remain unknown; absence from one dump does not establish removal.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (disabled, [L993](../../../stable-config/gameinfo.gi#L993)) |
| Experimental | `false` (disabled, [L993](../../../experimental-config/gameinfo.gi#L993)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (disabled, [L1168](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1168)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for absence from the current ConVar dump. Recognition and runtime behavior remain unresolved. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_particle_allowprerender"></a>
## `ConVars/r_particle_allowprerender`

Registered particle pre-render switch with no detailed help. The name does not establish that enabling it wastes speculative work.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L821](../../../stable-config/gameinfo.gi#L821)) |
| Experimental | `true` (active, [L821](../../../experimental-config/gameinfo.gi#L821)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L996](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L996)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Changing particle quality or scheduling can affect ability readability and effect timing as well as CPU/GPU work. No general FPS or latency benefit was measured.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_particle_batch_collections"></a>
## `ConVars/r_particle_batch_collections`

Selects particle collection batching. Valve stock gameinfo already enables it; the dump does not quantify a performance effect.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L822](../../../stable-config/gameinfo.gi#L822)); `1` (active, [L1298](../../../stable-config/gameinfo.gi#L1298)) |
| Experimental | `true` (active, [L822](../../../experimental-config/gameinfo.gi#L822)); `1` (active, [L1298](../../../experimental-config/gameinfo.gi#L1298)) |
| Stock gameinfo override | `1` (active, [L649](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L649)) |
| OptimizationLock pinned upstream | `true` (active, [L997](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L997)); `1` (active, [L1473](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1473)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. Valve stock gameinfo also assigns this key; distinguish that startup override from the engine-declared default.

**Benefits and trade-offs:** Changing particle quality or scheduling can affect ability readability and effect timing as well as CPU/GPU work. No general FPS or latency benefit was measured.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Multiple active occurrences are preserved; no engine winner is assumed. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-r_particle_explicit_fetch"></a>
## `ConVars/r_particle_explicit_fetch`

Candidate particle rendering or simulation scheduling control inherited in the config, but absent from the pinned ConVar dump. Current registration, meaning, and effect remain unknown; absence from one dump does not establish removal.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L615](../../../stable-config/gameinfo.gi#L615)) |
| Experimental | `false` (active, [L615](../../../experimental-config/gameinfo.gi#L615)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L802](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L802)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Changing particle quality or scheduling can affect ability readability and effect timing as well as CPU/GPU work. No general FPS or latency benefit was measured.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for absence from the current ConVar dump. Recognition and runtime behavior remain unresolved. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_particle_fixedrandomseeds"></a>
## `ConVars/r_particle_fixedrandomseeds`

Uses repeatable random seeds for easier particle debugging. This is documented as a debugging aid, not a performance optimization.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L823](../../../stable-config/gameinfo.gi#L823)) |
| Experimental | `true` (active, [L823](../../../experimental-config/gameinfo.gi#L823)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L998](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L998)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Use fixed seeds for easier debugging

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Changing particle quality or scheduling can affect ability readability and effect timing as well as CPU/GPU work. No general FPS or latency benefit was measured.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_particle_max_size_cull"></a>
## `ConVars/r_particle_max_size_cull`

Skips culling for particle systems larger than the threshold in all dimensions; those systems are drawn anyway. Lowering this threshold can skip more CPU culling rather than hide more particles.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `900` (active, [L616](../../../stable-config/gameinfo.gi#L616)) |
| Experimental | `900` (active, [L616](../../../experimental-config/gameinfo.gi#L616)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `900` (active, [L803](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L803)) |

**Valve registration:** default `1200`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Particle systems larger than this in every dimension skip culling to save CPU.  They will be drawn anyway.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Changing particle quality or scheduling can affect ability readability and effect timing as well as CPU/GPU work. No general FPS or latency benefit was measured.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/blob/195eb8a472fd29cc1cd53aec2ca2270fc8a0c88b/docs/TESTED-CHANGES.md).

<a id="setting-convars-r_particle_max_texture_layers"></a>
## `ConVars/r_particle_max_texture_layers`

Appears to limit texture layers in particle rendering; the current dump has no explanatory help or documented special-value semantics.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `4` (active, [L824](../../../stable-config/gameinfo.gi#L824)) |
| Experimental | `4` (active, [L824](../../../experimental-config/gameinfo.gi#L824)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `4` (active, [L999](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L999)) |

**Valve registration:** default `-1`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** PR65 records the owner reporting more jagged jetpack fire after removing the layer cap, so the value 4 was restored. Later bisect work isolated the minimum-timestep override; it does not turn layer-count comments into a complete engine specification.

**Benefits and trade-offs:** Texture detail, sampling quality, memory pressure, and streaming I/O can trade against each other. Neither a larger pool nor coarser mips proves an FPS improvement; these are not guaranteed to be GPU-only costs.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Owner-reported visual comparison in PR65; no current-build reproduction or quantified CPU/GPU cost.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/64); [evidence 4](https://github.com/ghempy53/deadlock-config/pull/65); [evidence 5](https://github.com/ghempy53/deadlock-config/pull/70).

<a id="setting-convars-r_particle_min_timestep"></a>
## `ConVars/r_particle_min_timestep`

Minimum simulation interval. Valve help describes interpolation for more frequent simulation but gives no unit. If measured in seconds, the disabled 0.00241 would correspond to about 415 intervals per second.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0.00241` (disabled, [L825](../../../stable-config/gameinfo.gi#L825)) |
| Experimental | `0.00241` (disabled, [L825](../../../experimental-config/gameinfo.gi#L825)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0.00241` (active, [L1000](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1000)) |

**Valve registration:** default `0`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** A minimum on particle simulation time, particle simulation happening more frequently than this will lerp.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** During the October 17 bisect the owner reported that jagged jetpack fire cleared with this override disabled. PR #70 records the report and #71 disabled it in stable. Keep it disabled. No live value was recorded.

**Benefits and trade-offs:** A positive minimum may interpolate intermediate frames. The owner reported jagged moving emitters. The effect on simulation cadence and CPU cost remains unmeasured.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for Valve interpolation help and recorded decision; owner-reported visual finding, not independently reproduced. Owner-reported visual bisect recorded in PR70. That PR still requested a follow-up after restoring HDR-off, and PR71 requested a stable check. No current-build reproduction or performance measurement exists in this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/69); [evidence 4](https://github.com/ghempy53/deadlock-config/pull/70); [evidence 5](https://github.com/ghempy53/deadlock-config/pull/71).

<a id="setting-convars-r_particle_mixed_resolution_viewstart"></a>
## `ConVars/r_particle_mixed_resolution_viewstart`

Registered distance-like control for mixed-resolution particle rendering; units, activation conditions, and near/far behavior are undocumented.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `16` (disabled, [L809](../../../stable-config/gameinfo.gi#L809)) |
| Experimental | `16` (disabled, [L809](../../../experimental-config/gameinfo.gi#L809)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `16` (disabled, [L984](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L984)) |

**Valve registration:** default `500`; bounds `not declared … not declared`; flags `developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Changing particle quality or scheduling can affect ability readability and effect timing as well as CPU/GPU work. No general FPS or latency benefit was measured.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_particle_model_new"></a>
## `ConVars/r_particle_model_new`

Registered particle rendering or simulation scheduling control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L895](../../../stable-config/gameinfo.gi#L895)) |
| Experimental | `false` (active, [L895](../../../experimental-config/gameinfo.gi#L895)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1070](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1070)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Changing particle quality or scheduling can affect ability readability and effect timing as well as CPU/GPU work. No general FPS or latency benefit was measured.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_particle_model_new8"></a>
## `ConVars/r_particle_model_new8`

Registered particle rendering or simulation scheduling control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L896](../../../stable-config/gameinfo.gi#L896)) |
| Experimental | `false` (active, [L896](../../../experimental-config/gameinfo.gi#L896)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1071](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1071)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Changing particle quality or scheduling can affect ability readability and effect timing as well as CPU/GPU work. No general FPS or latency benefit was measured.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_particle_model_per_thread_count"></a>
## `ConVars/r_particle_model_per_thread_count`

Appears to control how many particle models are assigned per thread; no algorithm or range is documented in this dump.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `64` (active, [L826](../../../stable-config/gameinfo.gi#L826)) |
| Experimental | `64` (active, [L826](../../../experimental-config/gameinfo.gi#L826)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `64` (active, [L1001](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1001)) |

**Valve registration:** default `32`; bounds `not declared … not declared`; flags `developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Changing particle quality or scheduling can affect ability readability and effect timing as well as CPU/GPU work. No general FPS or latency benefit was measured.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_particle_newinput"></a>
## `ConVars/r_particle_newinput`

Enables an input path in particle operators. Valve help does not describe its timing, visual, or performance consequences.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L897](../../../stable-config/gameinfo.gi#L897)) |
| Experimental | `true` (active, [L897](../../../experimental-config/gameinfo.gi#L897)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L1072](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1072)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Enable input path in particle ops

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Changing particle quality or scheduling can affect ability readability and effect timing as well as CPU/GPU work. No general FPS or latency benefit was measured.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_particle_skip_postsim"></a>
## `ConVars/r_particle_skip_postsim`

Appears to skip a particle post-simulation stage. Which operations are skipped, and whether they matter to current effects, remain undocumented.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L827](../../../stable-config/gameinfo.gi#L827)) |
| Experimental | `true` (active, [L827](../../../experimental-config/gameinfo.gi#L827)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L1002](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1002)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Changing particle quality or scheduling can affect ability readability and effect timing as well as CPU/GPU work. No general FPS or latency benefit was measured.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_particle_timescale"></a>
## `ConVars/r_particle_timescale`

Appears to scale particle simulation time. It is not a verified harmless quality control; effect timing could diverge from gameplay.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (disabled, [L810](../../../stable-config/gameinfo.gi#L810)) |
| Experimental | `1` (disabled, [L810](../../../experimental-config/gameinfo.gi#L810)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (disabled, [L985](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L985)) |

**Valve registration:** default `1`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Changing particle quality or scheduling can affect ability readability and effect timing as well as CPU/GPU work. No general FPS or latency benefit was measured.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_physics_particle_op_spawn_scale"></a>
## `ConVars/r_physics_particle_op_spawn_scale`

Appears to scale spawns from particle physics operators. The scope and exact zero semantics are not documented in the current dump.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L828](../../../stable-config/gameinfo.gi#L828)) |
| Experimental | `0` (active, [L828](../../../experimental-config/gameinfo.gi#L828)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1003](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1003)) |

**Valve registration:** default `1`; bounds `not declared … not declared`; flags `developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Changing particle quality or scheduling can affect ability readability and effect timing as well as CPU/GPU work. No general FPS or latency benefit was measured.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_pixelvisibility_partial"></a>
## `ConVars/r_pixelvisibility_partial`

Registered partial-visibility switch. Its name does not establish that it disables the entire pixel-visibility system or removes ray casts.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L898](../../../stable-config/gameinfo.gi#L898)) |
| Experimental | `false` (active, [L898](../../../experimental-config/gameinfo.gi#L898)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1073](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1073)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_post_bloom"></a>
## `ConVars/r_post_bloom`

Registered post-process bloom switch used by the captured video presets. Its declared default is false, unlike the stable inline claim of 1.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L783](../../../stable-config/gameinfo.gi#L783)) |
| Experimental | `0` (active, [L783](../../../experimental-config/gameinfo.gi#L783)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L958](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L958)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**UI binding** [popup_settings.xml L999](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/pak01_dir/panorama/layout/popups/popup_settings.xml#L999). Check saved and live values after changing this control.

**[Video preset requests](../sources.json)** 0 → `false` · 1 → `true` · 2 → `true` · 3 → `true`. Startup precedence unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Captured video presets assign this same name in the setting.* namespace. Check values after startup and after changing video settings; this data does not prove unconditional last-writer precedence. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/pak01_dir/cfg/video_defaults_0.txt); [evidence 4](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/pak01_dir/cfg/video_defaults_3.txt).

<a id="setting-convars-r_propsmaxdist"></a>
## `ConVars/r_propsmaxdist`

Sets a maximum visible distance; which prop categories respond and the distance units are not specified by the short help.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `600` (disabled, [L1032](../../../stable-config/gameinfo.gi#L1032)) |
| Experimental | `600` (disabled, [L1032](../../../experimental-config/gameinfo.gi#L1032)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `600` (disabled, [L1207](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1207)) |

**Valve registration:** default `1200`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Maximum visible distance

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_render_hair"></a>
## `ConVars/r_render_hair`

Registered rendering control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L899](../../../stable-config/gameinfo.gi#L899)) |
| Experimental | `false` (active, [L899](../../../experimental-config/gameinfo.gi#L899)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1074](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1074)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_renderdoc_auto_shader_pdbs"></a>
## `ConVars/r_renderdoc_auto_shader_pdbs`

Generates shader debug information automatically when making a RenderDoc capture; changing it does not establish a normal-gameplay improvement.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L900](../../../stable-config/gameinfo.gi#L900)) |
| Experimental | `false` (active, [L900](../../../experimental-config/gameinfo.gi#L900)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1075](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1075)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Automatically generate shader debug info on capture

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_rendersun"></a>
## `ConVars/r_rendersun`

Enables sun lighting rendering; visibility and lighting consequences must be checked if a changed value is actually honored.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L761](../../../stable-config/gameinfo.gi#L761)) |
| Experimental | `0` (active, [L761](../../../experimental-config/gameinfo.gi#L761)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L936](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L936)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Render sun lighting

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_ropetranslucent"></a>
## `ConVars/r_ropetranslucent`

Registered rendering control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L1106](../../../stable-config/gameinfo.gi#L1106)) |
| Experimental | `false` (active, [L1106](../../../experimental-config/gameinfo.gi#L1106)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1281](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1281)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_showdebugoverlays"></a>
## `ConVars/r_showdebugoverlays`

Enables rendering debug overlays.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (disabled, [L994](../../../stable-config/gameinfo.gi#L994)) |
| Experimental | `true` (disabled, [L994](../../../experimental-config/gameinfo.gi#L994)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (disabled, [L1169](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1169)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `cheat`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Set to render debug overlays

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_size_cull_threshold"></a>
## `ConVars/r_size_cull_threshold`

Sets a screen-size percentage below which objects are culled. Higher thresholds may remove smaller visible objects sooner; the help does not promise gameplay readability.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0.9` (active, [L617](../../../stable-config/gameinfo.gi#L617)) |
| Experimental | `0.9` (active, [L617](../../../experimental-config/gameinfo.gi#L617)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0.9` (active, [L804](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L804)) |

**Valve registration:** default `0.8`; bounds `not declared … not declared`; flags `developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Threshold of screen size percentage below which objects get culled

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_size_cull_threshold_shadow"></a>
## `ConVars/r_size_cull_threshold_shadow`

Sets a shadow-map size percentage below which objects are culled from the shadow pass.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `2.4` (active, [L745](../../../stable-config/gameinfo.gi#L745)) |
| Experimental | `2.4` (active, [L745](../../../experimental-config/gameinfo.gi#L745)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `2.4` (active, [L920](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L920)) |

**Valve registration:** default `0.2`; bounds `not declared … not declared`; flags `cheat`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Threshold of shadow map size percentage below which objects get culled

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Owner probe on 2026-11-03, build 6842. Local Hideout read 2.4, matching the request after normalization. No current or online readback.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/blob/aa3f4610b1dd6c04bc5c1c81859fc36ff0350cac/docs/research/OWNER-PROBE-2026-11-03.md).

<a id="setting-convars-r_skinning_enabled"></a>
## `ConVars/r_skinning_enabled`

Registered rendering control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (disabled, [L995](../../../stable-config/gameinfo.gi#L995)) |
| Experimental | `false` (disabled, [L995](../../../experimental-config/gameinfo.gi#L995)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (disabled, [L1170](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1170)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_skip_precache_validation_check"></a>
## `ConVars/r_skip_precache_validation_check`

Registered rendering control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L901](../../../stable-config/gameinfo.gi#L901)) |
| Experimental | `true` (active, [L901](../../../experimental-config/gameinfo.gi#L901)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L1076](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1076)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_smooth_morph_normals"></a>
## `ConVars/r_smooth_morph_normals`

Name suggests normal smoothing for morph deformation; the dump gives no further help.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L1107](../../../stable-config/gameinfo.gi#L1107)) |
| Experimental | `false` (active, [L1107](../../../experimental-config/gameinfo.gi#L1107)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1282](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1282)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `release`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested 0 may affect deformation shading only when the relevant path is active; no independent gain is established.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_ssao"></a>
## `ConVars/r_ssao`

Enables screen-space ambient occlusion, a screen-based shading effect that adds local occlusion darkening.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L762](../../../stable-config/gameinfo.gi#L762)) |
| Experimental | `0` (active, [L762](../../../experimental-config/gameinfo.gi#L762)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L937](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L937)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Set to use screen-space ambient occlusion

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_ssao_blur"></a>
## `ConVars/r_ssao_blur`

Registered blur switch for screen-space ambient occlusion. The help does not establish its pipeline cost or dependence on other AO switches.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L1108](../../../stable-config/gameinfo.gi#L1108)) |
| Experimental | `false` (active, [L1108](../../../experimental-config/gameinfo.gi#L1108)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1283](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1283)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_ssao_strength"></a>
## `ConVars/r_ssao_strength`

Registered ambient-occlusion strength control. Zero suggests no contribution, but the dump does not say that zero skips the AO render pass.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L763](../../../stable-config/gameinfo.gi#L763)) |
| Experimental | `0` (active, [L763](../../../experimental-config/gameinfo.gi#L763)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L938](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L938)) |

**Valve registration:** default `1.2`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_strip_invisible_during_sceneobject_update"></a>
## `ConVars/r_strip_invisible_during_sceneobject_update`

Registered rendering control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L902](../../../stable-config/gameinfo.gi#L902)) |
| Experimental | `1` (active, [L902](../../../experimental-config/gameinfo.gi#L902)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L1077](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1077)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_texture_budget_dynamic"></a>
## `ConVars/r_texture_budget_dynamic`

Allows the texture streaming budget to respond to GPU memory use. A requested pool size therefore need not remain a fixed allocation.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L1109](../../../stable-config/gameinfo.gi#L1109)) |
| Experimental | `1` (active, [L1109](../../../experimental-config/gameinfo.gi#L1109)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L1284](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1284)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Dynamically adjust texture streaming budget based on GPU memory usage.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Texture detail, sampling quality, memory pressure, and streaming I/O can trade against each other. Neither a larger pool nor coarser mips proves an FPS improvement; these are not guaranteed to be GPU-only costs.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_texture_budget_threshold"></a>
## `ConVars/r_texture_budget_threshold`

Texture pool reduction threshold. Help calls this a percentage of the budget without specifying the numeric convention. Reading 0.7 as 70% assumes a fractional scale. The registered default is 0.9, while stable’s comment gives 0.8.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0.7` (active, [L704](../../../stable-config/gameinfo.gi#L704)) |
| Experimental | `0.7` (active, [L704](../../../experimental-config/gameinfo.gi#L704)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0.7` (active, [L879](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L879)) |

**Valve registration:** default `0.9`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Reduce texture memory pool size when this percentage of the budget is full.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Texture detail, sampling quality, memory pressure, and streaming I/O can trade against each other. Neither a larger pool nor coarser mips proves an FPS improvement; these are not guaranteed to be GPU-only costs.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_texture_budget_update_period"></a>
## `ConVars/r_texture_budget_update_period`

Sets seconds between texture-memory-budget updates; a larger interval checks less often, without proving lower frame times.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0.5` (active, [L705](../../../stable-config/gameinfo.gi#L705)) |
| Experimental | `0.5` (active, [L705](../../../experimental-config/gameinfo.gi#L705)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0.5` (active, [L880](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L880)) |

**Valve registration:** default `0.1`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Time (in seconds) between updating texture memory budget.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Texture detail, sampling quality, memory pressure, and streaming I/O can trade against each other. Neither a larger pool nor coarser mips proves an FPS improvement; these are not guaranteed to be GPU-only costs.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/blob/195eb8a472fd29cc1cd53aec2ca2270fc8a0c88b/docs/TESTED-CHANGES.md).

<a id="setting-convars-r_texture_lod_scale"></a>
## `ConVars/r_texture_lod_scale`

Scales the requested texture size.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** blocked through gameinfo.

| Source | Assignments in source order |
| --- | --- |
| Stable | `8` (active, [L1110](../../../stable-config/gameinfo.gi#L1110)) |
| Experimental | `8` (active, [L1110](../../../experimental-config/gameinfo.gi#L1110)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `8` (active, [L1285](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1285)) |

**Valve registration:** default `1`; bounds `not declared … not declared`; flags `cheat gameinfo_cannot_override`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Scale factor for requested texture size (texture streaming)

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Texture detail, sampling quality, memory pressure, and streaming I/O can trade against each other. Neither a larger pool nor coarser mips proves an FPS improvement; these are not guaranteed to be GPU-only costs.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Flagged gameinfo_cannot_override: this file is not an authorized override for this ConVar. Two such lines read Valve's defaults at runtime (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Owner Hideout probe on 2026-11-03, build 6842. Read 1, consistent with the declared restriction. Current enforcement untested.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/blob/aa3f4610b1dd6c04bc5c1c81859fc36ff0350cac/docs/research/OWNER-PROBE-2026-11-03.md).

<a id="setting-convars-r_texture_nonstreaming_load"></a>
## `ConVars/r_texture_nonstreaming_load`

Allows immediate mip loading when texture headers arrive, where possible, to combine I/O and reduce loading latency. This does not disable all streaming.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L1111](../../../stable-config/gameinfo.gi#L1111)) |
| Experimental | `1` (active, [L1111](../../../experimental-config/gameinfo.gi#L1111)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L1286](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1286)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Allow immediately loading mips of textures (when possible) when their headers are loaded, saving IO & reducing latency.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Texture detail, sampling quality, memory pressure, and streaming I/O can trade against each other. Neither a larger pool nor coarser mips proves an FPS improvement; these are not guaranteed to be GPU-only costs.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_texture_pool_reduce_rate"></a>
## `ConVars/r_texture_pool_reduce_rate`

Sets the texture pool reduction rate in MB per second when over budget. This rate controls response to pressure, not the total pool size.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `512` (active, [L1112](../../../stable-config/gameinfo.gi#L1112)) |
| Experimental | `512` (active, [L1112](../../../experimental-config/gameinfo.gi#L1112)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `512` (active, [L1287](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1287)) |

**Valve registration:** default `256`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Reduce texture memory pool size by this many MB / s when over budget.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Texture detail, sampling quality, memory pressure, and streaming I/O can trade against each other. Neither a larger pool nor coarser mips proves an FPS improvement; these are not guaranteed to be GPU-only costs.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_texture_pool_size"></a>
## `ConVars/r_texture_pool_size`

Requests the total texture pool size in MB. This is a texture budget, not total VRAM consumption or a reservation guaranteeing every mip stays resident.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `6400` (active, [L1113](../../../stable-config/gameinfo.gi#L1113)) |
| Experimental | `6400` (active, [L1113](../../../experimental-config/gameinfo.gi#L1113)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `256` (active, [L1288](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1288)) |

**Valve registration:** default `1600`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Total size of the texture pool in MB

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Owner requested 3200 MB, then 6400 MB in experimental on 2026-10-17; PR73 copied 6400 to stable. The intent was to reduce pressure on streamed texture residency on the owner's 12 GB GPU. The chosen size is a preference, not a benchmark-derived optimum.

**Benefits and trade-offs:** Texture detail, sampling quality, memory pressure, and streaming I/O can trade against each other. Neither a larger pool nor coarser mips proves an FPS improvement; these are not guaranteed to be GPU-only costs.

**Applicability and effectiveness:** Both renderer captures contain a diagnostic about limiting the pool to the remaining memory budget. Whether this occurs at the owner’s setting is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. PR73 explicitly marked in-game testing outstanding. The audit confirms the requested 6400 value in both files, not actual residency, total VRAM use, or faster frame times.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/72); [evidence 4](https://github.com/ghempy53/deadlock-config/pull/73); [evidence 5](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/bin/win64/rendersystemdx11_strings.txt#L605); [evidence 6](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/bin/win64/rendersystemvulkan_strings.txt#L889).

<a id="setting-convars-r_texture_stream_max_resolution"></a>
## `ConVars/r_texture_stream_max_resolution`

Caps the top mip resolution requested for streamed textures. Its declared default is 2147483647; the current line requesting 128 is disabled. The dump declares a minimum of 512, so 128 is outside its declared range, not a measured runtime clamp in this audit.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `128` (disabled, [L1114](../../../stable-config/gameinfo.gi#L1114)) |
| Experimental | `128` (disabled, [L1114](../../../experimental-config/gameinfo.gi#L1114)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `128` (active, [L1289](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1289)) |

**Valve registration:** default `2147483647`; bounds `512 … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Maximum resolution for top mip level in streaming textures

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Outside declared bounds** 128. Rejection or clamping unverified.

**Why retained / provenance:** Owner retained the disabled 128 request after the particle bisect and carried the uncapped-by-this-line choice into stable in PR73. Do not re-enable it merely to match upstream.

**Benefits and trade-offs:** Texture detail, sampling quality, memory pressure, and streaming I/O can trade against each other. Neither a larger pool nor coarser mips proves an FPS improvement; these are not guaranteed to be GPU-only costs.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/71); [evidence 4](https://github.com/ghempy53/deadlock-config/pull/73).

<a id="setting-convars-r_texture_stream_mip_bias"></a>
## `ConVars/r_texture_stream_mip_bias`

Biases the mip level requested by texture streaming. The menu maps Low, Med and High to 2, 1 and 0. The actual mip selected for any one texture is unverified.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L706](../../../stable-config/gameinfo.gi#L706)) |
| Experimental | `1` (active, [L706](../../../experimental-config/gameinfo.gi#L706)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `3` (active, [L881](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L881)) |

**Valve registration:** default `0`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Biases the mip level the texture streaming system choses to stream for each texture.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**UI binding** [popup_settings.xml L992](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/pak01_dir/panorama/layout/popups/popup_settings.xml#L992). Check saved and live values after changing this control.

**[Video preset requests](../sources.json)** 0 → `2` · 1 → `1` · 2 → `0` · 3 → `0`. Startup precedence unverified.

**Why retained / provenance:** The owner requested slightly better textures on October 27. PR #91 changed both files from 2 to 1, matching preset 1 and the Med control. PRs #72 and #73 document the earlier choice of 2.

**Benefits and trade-offs:** Texture detail, sampling quality, memory pressure, and streaming I/O can trade against each other. Neither a larger pool nor coarser mips proves an FPS improvement; these are not guaranteed to be GPU-only costs.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. No isolated comparison of texture sharpness, VRAM use or frame times. The menu and saved value at startup are unknown.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/72); [evidence 4](https://github.com/ghempy53/deadlock-config/pull/73); [evidence 5](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/pak01_dir/cfg/video_defaults_0.txt); [evidence 6](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/pak01_dir/cfg/video_defaults_1.txt); [evidence 7](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/pak01_dir/cfg/video_defaults_2.txt); [evidence 8](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/pak01_dir/cfg/video_defaults_3.txt); [evidence 9](https://github.com/ghempy53/deadlock-config/pull/91).

<a id="setting-convars-r_texture_stream_resolution_bias"></a>
## `ConVars/r_texture_stream_resolution_bias`

Candidate texture streaming, sampling or lightmap resources control inherited in the config, but absent from the pinned ConVar dump. Current registration, meaning, and effect remain unknown; absence from one dump does not establish removal.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0.01` (active, [L1115](../../../stable-config/gameinfo.gi#L1115)) |
| Experimental | `0.01` (active, [L1115](../../../experimental-config/gameinfo.gi#L1115)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0.01` (active, [L1290](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1290)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Texture detail, sampling quality, memory pressure, and streaming I/O can trade against each other. Neither a larger pool nor coarser mips proves an FPS improvement; these are not guaranteed to be GPU-only costs.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for absence from the current ConVar dump. Recognition and runtime behavior remain unresolved. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_texturefilteringquality"></a>
## `ConVars/r_texturefilteringquality`

Chooses texture sampling: 0 bilinear, 1 trilinear, 2/3/4/5 anisotropic 2x/4x/8x/16x. Filtering is distinct from streamed mip resolution and pool capacity.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L707](../../../stable-config/gameinfo.gi#L707)) |
| Experimental | `0` (active, [L707](../../../experimental-config/gameinfo.gi#L707)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L882](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L882)) |

**Valve registration:** default `1`; bounds `not declared … not declared`; flags `defensive developmentonly snapshot_ignored`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** 0: Bilinear, 1: Trilinear, 2: Aniso 2x, 3: Aniso 4x, 4: Aniso 8x, 5: Aniso 16x

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** PR71 restored bilinear filtering after the jagged-fire investigation; the later texture requests changed pool size and mip bias, not this filtering choice.

**Benefits and trade-offs:** Bilinear sampling can visibly reduce oblique-surface texture quality compared with anisotropic filtering; no hardware-specific FPS cost or benefit was measured.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/63); [evidence 4](https://github.com/ghempy53/deadlock-config/pull/71); [evidence 5](https://github.com/ghempy53/deadlock-config/pull/73).

<a id="setting-convars-r_translucent"></a>
## `ConVars/r_translucent`

Enables translucent geometry rendering; disabling it can hide effects, not just remove a cosmetic pass.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (disabled, [L996](../../../stable-config/gameinfo.gi#L996)) |
| Experimental | `false` (disabled, [L996](../../../experimental-config/gameinfo.gi#L996)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (disabled, [L1171](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1171)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Enable rendering of translucent geometry

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_update_particles_on_render_only_frames"></a>
## `ConVars/r_update_particles_on_render_only_frames`

By its name, permits particle updates on frames that render without a game tick. The dump has no help; enabling it cannot be described as necessarily reducing particle work.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L829](../../../stable-config/gameinfo.gi#L829)) |
| Experimental | `true` (active, [L829](../../../experimental-config/gameinfo.gi#L829)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L1004](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1004)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Changing particle quality or scheduling can affect ability readability and effect timing as well as CPU/GPU work. No general FPS or latency benefit was measured.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_vma_defrag_algorithm"></a>
## `ConVars/r_vma_defrag_algorithm`

The defragmentation modes listed in console help are 0 Fast, 1 Balanced, 2 Full and 3 Extensive.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L852](../../../stable-config/gameinfo.gi#L852)) |
| Experimental | `0` (active, [L852](../../../experimental-config/gameinfo.gi#L852)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1027](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1027)) |

**Valve registration:** default `1`; bounds `not declared … not declared`; flags `developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Defrag algorithm 0=Fast 1=Balanced 2=full 3=Extensive

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** The name and upstream comment suggest Vulkan memory allocation. The registration does not identify the rendering backend. No effect has been demonstrated on DX11 or Vulkan. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_wait_on_present"></a>
## `ConVars/r_wait_on_present`

Registered rendering control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (disabled, [L997](../../../stable-config/gameinfo.gi#L997)) |
| Experimental | `true` (disabled, [L997](../../../experimental-config/gameinfo.gi#L997)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (disabled, [L1172](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1172)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_world_wind_frequency_grass"></a>
## `ConVars/r_world_wind_frequency_grass`

Registered environment animation or vegetation control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1116](../../../stable-config/gameinfo.gi#L1116)) |
| Experimental | `0` (active, [L1116](../../../experimental-config/gameinfo.gi#L1116)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1291](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1291)) |

**Valve registration:** default `0.03`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_world_wind_frequency_trees"></a>
## `ConVars/r_world_wind_frequency_trees`

Registered environment animation or vegetation control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1117](../../../stable-config/gameinfo.gi#L1117)) |
| Experimental | `0` (active, [L1117](../../../experimental-config/gameinfo.gi#L1117)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1292](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1292)) |

**Valve registration:** default `0.003`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-r_world_wind_strength"></a>
## `ConVars/r_world_wind_strength`

Registered environment animation or vegetation control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L830](../../../stable-config/gameinfo.gi#L830)) |
| Experimental | `0` (active, [L830](../../../experimental-config/gameinfo.gi#L830)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1005](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1005)) |

**Valve registration:** default `40`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-sc_aggregate_bvh_threshold"></a>
## `ConVars/sc_aggregate_bvh_threshold`

Registered scene traversal, visibility or geometry detail control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `256` (active, [L837](../../../stable-config/gameinfo.gi#L837)) |
| Experimental | `256` (active, [L837](../../../experimental-config/gameinfo.gi#L837)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `256` (active, [L1012](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1012)) |

**Valve registration:** default `128`; bounds `not declared … not declared`; flags `developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/blob/195eb8a472fd29cc1cd53aec2ca2270fc8a0c88b/docs/TESTED-CHANGES.md).

<a id="setting-convars-sc_aggregate_gpu_culling_show_culled"></a>
## `ConVars/sc_aggregate_gpu_culling_show_culled`

The captured Valve help documents this control in scene traversal, visibility or geometry detail. No additional Deadlock-specific implementation detail was established beyond the help reproduced in the reference.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (disabled, [L998](../../../stable-config/gameinfo.gi#L998)) |
| Experimental | `true` (disabled, [L998](../../../experimental-config/gameinfo.gi#L998)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (disabled, [L1173](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1173)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `developmentonly menubar_item`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** SceneSystem/Aggregates/Show GPU Culled Meshes

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-sc_aggregate_gpu_vis_culling"></a>
## `ConVars/sc_aggregate_gpu_vis_culling`

Candidate scene traversal, visibility or geometry detail control inherited in the config, but absent from the pinned ConVar dump. Current registration, meaning, and effect remain unknown; absence from one dump does not establish removal.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L1131](../../../stable-config/gameinfo.gi#L1131)) |
| Experimental | `true` (active, [L1131](../../../experimental-config/gameinfo.gi#L1131)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L1306](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1306)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for absence from the current ConVar dump. Recognition and runtime behavior remain unresolved. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-sc_aggregate_indirect_draw_compaction_threshold"></a>
## `ConVars/sc_aggregate_indirect_draw_compaction_threshold`

Sets the indirect-draw count threshold at which compaction is performed.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (disabled, [L845](../../../stable-config/gameinfo.gi#L845)) |
| Experimental | `1` (disabled, [L845](../../../experimental-config/gameinfo.gi#L845)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (disabled, [L1020](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1020)) |

**Valve registration:** default `8`; bounds `1 … not declared`; flags `release`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Threshold of indirect draws when we will do compaction

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-sc_aggregate_render_mesh_shader"></a>
## `ConVars/sc_aggregate_render_mesh_shader`

Uses mesh shaders instead of draw calls when available. Availability depends on the renderer and device; this is not evidence that DX11 uses mesh shaders.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (disabled, [L847](../../../stable-config/gameinfo.gi#L847)); `false` (disabled, [L999](../../../stable-config/gameinfo.gi#L999)) |
| Experimental | `true` (disabled, [L847](../../../experimental-config/gameinfo.gi#L847)); `false` (disabled, [L999](../../../experimental-config/gameinfo.gi#L999)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (disabled, [L1022](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1022)); `false` (disabled, [L1174](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1174)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Using mesh shaders if available instead of drawcalls

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-sc_aggregate_rtproxy_instanced_geo"></a>
## `ConVars/sc_aggregate_rtproxy_instanced_geo`

Registered scene traversal, visibility or geometry detail control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (disabled, [L848](../../../stable-config/gameinfo.gi#L848)) |
| Experimental | `false` (disabled, [L848](../../../experimental-config/gameinfo.gi#L848)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (disabled, [L1023](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1023)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-sc_aggregate_rtproxy_unique_geo"></a>
## `ConVars/sc_aggregate_rtproxy_unique_geo`

Registered scene traversal, visibility or geometry detail control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (disabled, [L849](../../../stable-config/gameinfo.gi#L849)) |
| Experimental | `false` (disabled, [L849](../../../experimental-config/gameinfo.gi#L849)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (disabled, [L1024](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1024)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-sc_aggregate_show_outside_vis"></a>
## `ConVars/sc_aggregate_show_outside_vis`

Registered scene traversal, visibility or geometry detail control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (disabled, [L1000](../../../stable-config/gameinfo.gi#L1000)) |
| Experimental | `true` (disabled, [L1000](../../../experimental-config/gameinfo.gi#L1000)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (disabled, [L1175](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1175)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-sc_allow_dithered_lod"></a>
## `ConVars/sc_allow_dithered_lod`

Allows dithered transitions between detail levels; disabling it can change how transitions look if the path is used.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L838](../../../stable-config/gameinfo.gi#L838)) |
| Experimental | `false` (active, [L838](../../../experimental-config/gameinfo.gi#L838)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1013](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1013)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Allow use of dithered lod transitions

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-sc_cache_envmap_lpv_lookup"></a>
## `ConVars/sc_cache_envmap_lpv_lookup`

Registered scene traversal, visibility or geometry detail control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L1132](../../../stable-config/gameinfo.gi#L1132)) |
| Experimental | `true` (active, [L1132](../../../experimental-config/gameinfo.gi#L1132)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L1307](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1307)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-sc_clutter_density_full_size"></a>
## `ConVars/sc_clutter_density_full_size`

Sets the screen size where clutter reaches full density.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0.5` (active, [L1133](../../../stable-config/gameinfo.gi#L1133)) |
| Experimental | `0.5` (active, [L1133](../../../experimental-config/gameinfo.gi#L1133)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0.5` (active, [L1308](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1308)) |

**Valve registration:** default `0.0075`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Screen-size where clutter will be full density

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-sc_clutter_density_none_size"></a>
## `ConVars/sc_clutter_density_none_size`

Sets the screen size where clutter disappears. The configured 1 exceeds the configured full-density 0.5; behavior of that ordering is unverified.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L1134](../../../stable-config/gameinfo.gi#L1134)) |
| Experimental | `1` (active, [L1134](../../../experimental-config/gameinfo.gi#L1134)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L1309](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1309)) |

**Valve registration:** default `0.0035`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Screen-size where clutter will be gone

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-sc_clutter_enable"></a>
## `ConVars/sc_clutter_enable`

Enables clutter drawing. Hiding clutter is the intended reduction in visible detail; any FPS benefit remains unmeasured.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L784](../../../stable-config/gameinfo.gi#L784)) |
| Experimental | `false` (active, [L784](../../../experimental-config/gameinfo.gi#L784)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L959](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L959)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `developmentonly menubar_item`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** SceneSystem/Clutter/Draw Clutter

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-sc_disable_procedural_layer_rendering"></a>
## `ConVars/sc_disable_procedural_layer_rendering`

Registered scene traversal, visibility or geometry detail control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (disabled, [L1001](../../../stable-config/gameinfo.gi#L1001)) |
| Experimental | `false` (disabled, [L1001](../../../experimental-config/gameinfo.gi#L1001)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (disabled, [L1176](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1176)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `cheat gameinfo_cannot_override`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Flagged gameinfo_cannot_override: this file is not an authorized override for this ConVar. Two such lines read Valve's defaults at runtime (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-sc_disable_spotlight_shadows"></a>
## `ConVars/sc_disable_spotlight_shadows`

Registered lighting, shadows or post-processing control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** blocked through gameinfo.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L1135](../../../stable-config/gameinfo.gi#L1135)) |
| Experimental | `1` (active, [L1135](../../../experimental-config/gameinfo.gi#L1135)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L1310](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1310)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `cheat gameinfo_cannot_override`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Flagged gameinfo_cannot_override: this file is not an authorized override for this ConVar. Two such lines read Valve's defaults at runtime (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Owner Hideout probe on 2026-11-03, build 6842. Read false, consistent with the declared restriction. Current enforcement untested.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/blob/aa3f4610b1dd6c04bc5c1c81859fc36ff0350cac/docs/research/OWNER-PROBE-2026-11-03.md).

<a id="setting-convars-sc_dithered_lod_transition_amt"></a>
## `ConVars/sc_dithered_lod_transition_amt`

Sets the portion of the transition between two LODs over which dithering is used.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1136](../../../stable-config/gameinfo.gi#L1136)) |
| Experimental | `0` (active, [L1136](../../../experimental-config/gameinfo.gi#L1136)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1311](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1311)) |

**Valve registration:** default `0.075`; bounds `0 … 0.2`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Percentage of the transition between two lods we will apply a dither

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-sc_force_materials_batchable"></a>
## `ConVars/sc_force_materials_batchable`

Registered force-batching switch with no help. The name is not evidence that batching is safe for every material.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (disabled, [L868](../../../stable-config/gameinfo.gi#L868)) |
| Experimental | `true` (disabled, [L868](../../../experimental-config/gameinfo.gi#L868)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (disabled, [L1043](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1043)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `cheat`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-sc_hdr_enabled_override"></a>
## `ConVars/sc_hdr_enabled_override`

Selects internal HDR rendering: -1 default, 0 NoHdr, 1 Hdr, 2 Hdr 1010102, 3 Hdr 111110. This concerns rendering buffers; it is not synonymous with HDR output to an HDR-capable monitor.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1137](../../../stable-config/gameinfo.gi#L1137)) |
| Experimental | `0` (active, [L1137](../../../experimental-config/gameinfo.gi#L1137)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1312](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1312)) |

**Valve registration:** default `-1`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Override default setting for HDR rendering. -1 default, 0 NoHdr, 1 Hdr, 2 Hdr 1010102 3 Hdr 111110

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited HDR-off preference was temporarily removed during the fire bisect, then restored in PR70 after the report implicated particle minimum timestep. HDR-off was not established as a general quality or performance improvement.

**Benefits and trade-offs:** Internal non-HDR rendering can change precision and bright-effect appearance. Having an SDR monitor is not evidence that disabling internal HDR is beneficial.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/66); [evidence 4](https://github.com/ghempy53/deadlock-config/pull/67); [evidence 5](https://github.com/ghempy53/deadlock-config/pull/68); [evidence 6](https://github.com/ghempy53/deadlock-config/pull/70).

<a id="setting-convars-sc_instanced_mesh_enable"></a>
## `ConVars/sc_instanced_mesh_enable`

The captured Valve help documents this control in scene traversal, visibility or geometry detail. No additional Deadlock-specific implementation detail was established beyond the help reproduced in the reference.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L1138](../../../stable-config/gameinfo.gi#L1138)) |
| Experimental | `false` (active, [L1138](../../../experimental-config/gameinfo.gi#L1138)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1313](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1313)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat developmentonly menubar_item`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** SceneSystem/Instanced/Draw Instanced

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-sc_instanced_mesh_gpu_density_culling"></a>
## `ConVars/sc_instanced_mesh_gpu_density_culling`

Selects density culling when that culling feature is available. Disabling a culling method is not automatically less rendering work.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L1139](../../../stable-config/gameinfo.gi#L1139)) |
| Experimental | `false` (active, [L1139](../../../experimental-config/gameinfo.gi#L1139)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1314](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1314)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Toggles density culling (if enabled)

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-sc_instanced_mesh_lod_bias"></a>
## `ConVars/sc_instanced_mesh_lod_bias`

Biases LOD selection for instanced meshes. The help does not provide the mathematical mapping or establish that every mesh is affected.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0.001` (disabled, [L835](../../../stable-config/gameinfo.gi#L835)) |
| Experimental | `0.001` (disabled, [L835](../../../experimental-config/gameinfo.gi#L835)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0.001` (disabled, [L1010](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1010)) |

**Valve registration:** default `1.25`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Bias for LOD selection of instanced meshes

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-sc_instanced_mesh_lod_bias_shadow"></a>
## `ConVars/sc_instanced_mesh_lod_bias_shadow`

Biases instanced-mesh LOD selection in shadow maps.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0.001` (disabled, [L836](../../../stable-config/gameinfo.gi#L836)) |
| Experimental | `0.001` (disabled, [L836](../../../experimental-config/gameinfo.gi#L836)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0.001` (disabled, [L1011](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1011)) |

**Valve registration:** default `1.75`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Bias for LOD selection of instanced meshes in shadowmaps

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-sc_instanced_mesh_motion_vectors"></a>
## `ConVars/sc_instanced_mesh_motion_vectors`

Enables motion-vector support for instanced meshes. Motion vectors can serve several rendering paths; the help does not limit their use to motion blur.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L839](../../../stable-config/gameinfo.gi#L839)) |
| Experimental | `0` (active, [L839](../../../experimental-config/gameinfo.gi#L839)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1014](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1014)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Toggles motion vector support for instanced meshes

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-sc_instanced_mesh_opaque_fade"></a>
## `ConVars/sc_instanced_mesh_opaque_fade`

Enables fading support for instanced meshes.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L857](../../../stable-config/gameinfo.gi#L857)) |
| Experimental | `false` (active, [L857](../../../experimental-config/gameinfo.gi#L857)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1032](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1032)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Toggles fade support for instanced meshes

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-sc_instanced_mesh_size_cull_bias"></a>
## `ConVars/sc_instanced_mesh_size_cull_bias`

Biases size-based culling for instanced meshes; the help does not provide its exact scale.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `10` (disabled, [L833](../../../stable-config/gameinfo.gi#L833)) |
| Experimental | `10` (disabled, [L833](../../../experimental-config/gameinfo.gi#L833)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `10` (disabled, [L1008](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1008)) |

**Valve registration:** default `1.5`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Bias for size culling of instanced meshes

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-sc_instanced_mesh_size_cull_bias_shadow"></a>
## `ConVars/sc_instanced_mesh_size_cull_bias_shadow`

Biases size-based culling for instanced meshes in shadow maps.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `10` (active, [L840](../../../stable-config/gameinfo.gi#L840)) |
| Experimental | `10` (active, [L840](../../../experimental-config/gameinfo.gi#L840)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `10` (active, [L1015](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1015)) |

**Valve registration:** default `2`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Bias for size culling instanced meshes in shadowmaps

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-sc_layer_batch_threshold"></a>
## `ConVars/sc_layer_batch_threshold`

Registered scene traversal, visibility or geometry detail control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `256` (active, [L841](../../../stable-config/gameinfo.gi#L841)) |
| Experimental | `256` (active, [L841](../../../experimental-config/gameinfo.gi#L841)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `256` (active, [L1016](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1016)) |

**Valve registration:** default `128`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/blob/195eb8a472fd29cc1cd53aec2ca2270fc8a0c88b/docs/TESTED-CHANGES.md).

<a id="setting-convars-sc_layer_batch_threshold_fullsort"></a>
## `ConVars/sc_layer_batch_threshold_fullsort`

Possible threshold for full sorting of layer batches. Both configs and upstream request 120 and later 20. Stock requests 20 and the registered default is 80. Loader behavior and cost are unverified.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `120` (active, [L842](../../../stable-config/gameinfo.gi#L842)); `20` (active, [L1255](../../../stable-config/gameinfo.gi#L1255)) |
| Experimental | `120` (active, [L842](../../../experimental-config/gameinfo.gi#L842)); `20` (active, [L1255](../../../experimental-config/gameinfo.gi#L1255)) |
| Stock gameinfo override | `20` (active, [L606](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L606)) |
| OptimizationLock pinned upstream | `120` (active, [L1017](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1017)); `20` (active, [L1430](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1430)) |

**Valve registration:** default `80`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. Valve stock gameinfo also assigns this key; distinguish that startup override from the engine-declared default.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Multiple active occurrences are preserved; no engine winner is assumed. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-sc_max_framebuffer_copies_per_layer"></a>
## `ConVars/sc_max_framebuffer_copies_per_layer`

Registered scene traversal, visibility or geometry detail control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1140](../../../stable-config/gameinfo.gi#L1140)) |
| Experimental | `0` (active, [L1140](../../../experimental-config/gameinfo.gi#L1140)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1315](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1315)) |

**Valve registration:** default `1`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-sc_screen_size_lod_scale_override"></a>
## `ConVars/sc_screen_size_lod_scale_override`

Appears to override the screen-size LOD scale; the dump gives no formula or special-value semantics.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0.55` (active, [L618](../../../stable-config/gameinfo.gi#L618)) |
| Experimental | `0.55` (active, [L618](../../../experimental-config/gameinfo.gi#L618)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0.55` (active, [L805](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L805)) |

**Valve registration:** default `-1`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-sc_skip_traversal"></a>
## `ConVars/sc_skip_traversal`

Registered scene traversal, visibility or geometry detail control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (disabled, [L1002](../../../stable-config/gameinfo.gi#L1002)) |
| Experimental | `true` (disabled, [L1002](../../../experimental-config/gameinfo.gi#L1002)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (disabled, [L1177](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1177)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-sc_throw_away_all_layers"></a>
## `ConVars/sc_throw_away_all_layers`

Registered scene traversal, visibility or geometry detail control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (disabled, [L1003](../../../stable-config/gameinfo.gi#L1003)) |
| Experimental | `true` (disabled, [L1003](../../../experimental-config/gameinfo.gi#L1003)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (disabled, [L1178](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1178)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Culling and LOD changes can cause pop-in or hide small geometry. Fewer culling checks can also increase drawing; benefit depends on the scene and active path.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-sparseshadowtree_disable_add_layers"></a>
## `ConVars/sparseshadowtree_disable_add_layers`

Disables sparse shadow tree runtime layers for debugging; Valve warns that eligible geometry can be excluded if that system is otherwise enabled.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L1156](../../../stable-config/gameinfo.gi#L1156)) |
| Experimental | `false` (active, [L1156](../../../experimental-config/gameinfo.gi#L1156)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1331](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1331)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Disable SST runtime layers, for debugging (will exclude geo that CAN render into SST if SST otherwise enabled)

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-sparseshadowtree_disable_for_viewmodel"></a>
## `ConVars/sparseshadowtree_disable_for_viewmodel`

Disables sparse shadow tree generation/runtime for the viewmodel and uses the original cascaded shadows instead.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L746](../../../stable-config/gameinfo.gi#L746)) |
| Experimental | `1` (active, [L746](../../../experimental-config/gameinfo.gi#L746)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L921](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L921)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Disable SST generation and runtime for viewmodel (use original CSM rendering).

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-sparseshadowtree_enable_rendering"></a>
## `ConVars/sparseshadowtree_enable_rendering`

Enables runtime sparse shadow trees for static geometry rendered into shadow cascades.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L747](../../../stable-config/gameinfo.gi#L747)) |
| Experimental | `0` (active, [L747](../../../experimental-config/gameinfo.gi#L747)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L922](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L922)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Enable use of SST at runtime (static geo rendered into cascades via SST).

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-sparseshadowtree_leaf_precision_viewmodel"></a>
## `ConVars/sparseshadowtree_leaf_precision_viewmodel`

Sets depth-compression precision in sparse shadow tree leaf nodes for the viewmodel.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L903](../../../stable-config/gameinfo.gi#L903)) |
| Experimental | `0` (active, [L903](../../../experimental-config/gameinfo.gi#L903)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1078](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1078)) |

**Valve registration:** default `0.0005`; bounds `not declared … not declared`; flags `developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** (viewmodel) precision for depth compression at SST leaf nodes.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-vis_sunlight_enable"></a>
## `ConVars/vis_sunlight_enable`

Chooses sunlight PVS versus sky PVS for sunlight views. Setting zero does not itself mean sun lighting is disabled.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L1161](../../../stable-config/gameinfo.gi#L1161)) |
| Experimental | `false` (active, [L1161](../../../experimental-config/gameinfo.gi#L1161)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1336](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1336)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Toggle whether to use sunlight PVS for sunlight views (0 = sky PVS, 1 = sunlight PVS)

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-volume_fog_enable_jitter"></a>
## `ConVars/volume_fog_enable_jitter`

Registered lighting, shadows or post-processing control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L1007](../../../stable-config/gameinfo.gi#L1007)) |
| Experimental | `false` (active, [L1007](../../../experimental-config/gameinfo.gi#L1007)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1182](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1182)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Lighting/shadow reductions can alter visibility, depth cues, and effect readability. A requested reduction is not proof the relevant pass is disabled or cheaper.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two local readbacks matched cheat-flagged requests in the tested 3.8 file (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-volume_fog_intermediate_textures_hdr"></a>
## `ConVars/volume_fog_intermediate_textures_hdr`

Registered internal fog-texture HDR switch with no help. Internal buffer precision is distinct from the monitor HDR setting.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L789](../../../stable-config/gameinfo.gi#L789)) |
| Experimental | `false` (active, [L789](../../../experimental-config/gameinfo.gi#L789)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L964](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L964)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Texture detail, sampling quality, memory pressure, and streaming I/O can trade against each other. Neither a larger pool nor coarser mips proves an FPS improvement; these are not guaranteed to be GPU-only costs.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-wind_system_default_resolution_xy"></a>
## `ConVars/wind_system_default_resolution_xy`

Registered environment animation or vegetation control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1162](../../../stable-config/gameinfo.gi#L1162)) |
| Experimental | `0` (active, [L1162](../../../experimental-config/gameinfo.gi#L1162)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1337](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1337)) |

**Valve registration:** default `256`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-wind_system_temporal_smoothing"></a>
## `ConVars/wind_system_temporal_smoothing`

Registered environment animation or vegetation control with no explanatory help in the pinned dump. Its exact behavior, special values, and practical effect remain unverified; the variable name alone is insufficient evidence.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L1163](../../../stable-config/gameinfo.gi#L1163)) |
| Experimental | `false` (active, [L1163](../../../experimental-config/gameinfo.gi#L1163)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1338](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1338)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).
