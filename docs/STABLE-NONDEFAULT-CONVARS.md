# Stable config: convars changed from Valve's defaults

Generated 2026-12-16 by `python3 utils/nondefaults.py` from [`stable-config/gameinfo.gi`](../stable-config/gameinfo.gi)
(upstream comparison: OptimizationLock `235825230e0d1a2402fc4ce26ca2de7af5a38c0e`; adoption history and owner edits are in [CONFIGS.md](CONFIGS.md)).
Valve data: [GameTracking-Deadlock `f01138f`](https://github.com/SteamTracking/GameTracking-Deadlock/tree/f01138fa6ce761352d3e3cc76661d6b9731602ad), build 6913 (`DumpSource2/convars.txt` and
`game/citadel/gameinfo.gi`). Regenerate after every upstream sync or game patch; don't edit by hand.

- Only active lines count; commented-out lines are ignored. Values are compared after normalising booleans
  (`true`/`1`, `false`/`0`) and number formats, so `"1.0"` equals a default of `1`.
- **Flags** are captured registration metadata, not a runtime test. `replicated` marks server synchronization;
  `gamedll-only registration` is not evidence of an online client performance benefit; `gameinfo_cannot_override`
  explicitly disallows gameinfo overrides. `archive`, `cheat` and `developmentonly` do not establish load order,
  menu precedence or successful startup application. Absent names remain unresolved, not proven removed.
  `stock assignments: X` lists stock declarations when they differ. Duplicate occurrences are retained without assuming a winner.
- **Explanations survive regeneration:** use the [complete setting reference](SETTING-REFERENCE.md), backed by
  durable metadata in `docs/reference/`, for purpose, provenance, applicability, trade-offs and unresolved tests.
  This generated report is an assignment inventory, not a list of effective changes.
- **Line** is the line in `stable-config/gameinfo.gi`; **Group** is the nearest section header above it.

## Nondefault custom assignments (293)

| Line | Convar | Stable | Valve default | Group | Flags |
| ---: | --- | --- | --- | --- | --- |
| 611 | `citadel_trooper_glow_disabled` | `true` | `false` | Preferences / 0. IMPORTANT |  |
| 614 | `r_citadel_enable_pano_world_blur` | `true` | (not in dump) | Preferences / 0. IMPORTANT | absent from captured dump; status unresolved |
| 615 | `r_particle_explicit_fetch` | `false` | (not in dump) | Preferences / 0. IMPORTANT | absent from captured dump; status unresolved |
| 616 | `r_particle_max_size_cull` | `900` | `1200` | Preferences / 0. IMPORTANT | developmentonly |
| 617 | `r_size_cull_threshold` | `0.9` | `0.8` | Preferences / 0. IMPORTANT | developmentonly |
| 618 | `sc_screen_size_lod_scale_override` | `0.55` | `-1` | Preferences / 0. IMPORTANT | developmentonly |
| 619 | `steam_inputhandler_enabled` | `false` | `true` | Preferences / 0. IMPORTANT | developmentonly |
| 623 | `r_farz` | `6800` | `-1` | Preferences / Render Distance | cheat |
| 624 | `r_mapextents` | `6800` | `16384` | Preferences / Render Distance | cheat |
| 632 | `citadel_boss_glow_disabled` | `1` | `false` | Preferences / 1. Outlines |  |
| 638 | `r_aspectratio` | `2.54` | `0` | Preferences / 2. Field of View | developmentonly |
| 642 | `panorama_min_comp_layer_cache_cost` | `0` | `4096` | Preferences / 3. HUD | developmentonly |
| 644 | `citadel_damage_text_batching_window_ability` | `1000` | (not in dump) | Preferences / 3. HUD | absent from captured dump; status unresolved |
| 645 | `citadel_distance_mouse_move_for_minimap_drawing` | `1` | (not in dump) | Preferences / 3. HUD | absent from captured dump; status unresolved |
| 646 | `citadel_hideout_ball_show_juggle_count` | `1` | (not in dump) | Preferences / 3. HUD | absent from captured dump; status unresolved |
| 647 | `citadel_hideout_ball_show_juggle_fx` | `1` | (not in dump) | Preferences / 3. HUD | absent from captured dump; status unresolved |
| 650 | `citadel_minimap_trooper_size` | `2` | `3` | Preferences / 3. HUD |  |
| 651 | `citadel_show_minimap_reveal_indicators` | `true` | (not in dump) | Preferences / 3. HUD | absent from captured dump; status unresolved |
| 652 | `citadel_show_old_neutral_camp_icons` | `false` | `true` | Preferences / 3. HUD | developmentonly |
| 653 | `citadel_unit_status_old_update_rate` | `15` | (not in dump) | Preferences / 3. HUD | absent from captured dump; status unresolved |
| 654 | `citadel_unit_status_single_bar_mode` | `false` | (not in dump) | Preferences / 3. HUD | absent from captured dump; status unresolved |
| 655 | `citadel_unit_status_stamina_low_pips` | `7` | (not in dump) | Preferences / 3. HUD | absent from captured dump; status unresolved |
| 656 | `minimap_trooper_update_rate_hz` | `2` | `5` | Preferences / 3. HUD | developmentonly, gamedll-only registration |
| 657 | `panorama_comp_layer_lru_lifetime` | `4` | `1` | Preferences / 3. HUD | developmentonly |
| 658 | `v8_maximum_heap_size_mb` | `1024` | `512` | Preferences / 3. HUD | developmentonly |
| 659 | `citadel_unit_status_hide_names` | `true` | `false` | Preferences / 3. HUD | cheat |
| 662 | `citadel_unit_status_max_distance_scale` | `1.3` | `1` | Preferences / 3.1 Enemy health numbers and damage numbers (experimental, 2026-10-27) | developmentonly |
| 663 | `citadel_unit_status_offset_player_z_offset_adjustment` | `48` | `16` | Preferences / 3.1 Enemy health numbers and damage numbers (experimental, 2026-10-27) | developmentonly |
| 664 | `citadel_damage_text_height_offset_near` | `134` | `130` | Preferences / 3.1 Enemy health numbers and damage numbers (experimental, 2026-10-27) | developmentonly |
| 665 | `citadel_damage_text_height_offset_far` | `214` | `200` | Preferences / 3.1 Enemy health numbers and damage numbers (experimental, 2026-10-27) | developmentonly |
| 666 | `citadel_damage_text_new_bullet_offset_x` | `45` | `30` | Preferences / 3.1 Enemy health numbers and damage numbers (experimental, 2026-10-27) | developmentonly |
| 667 | `citadel_damage_text_new_ability_offset_x` | `35` | `20` | Preferences / 3.1 Enemy health numbers and damage numbers (experimental, 2026-10-27) | developmentonly |
| 668 | `citadel_damage_text_new_melee_offset_x` | `35` | `20` | Preferences / 3.1 Enemy health numbers and damage numbers (experimental, 2026-10-27) | developmentonly |
| 669 | `citadel_damage_text_new_pure_offset_x` | `40` | `25` | Preferences / 3.1 Enemy health numbers and damage numbers (experimental, 2026-10-27) | developmentonly |
| 670 | `citadel_damage_text_dynamic_emphasis` | `false` | `true` | Preferences / 3.1 Enemy health numbers and damage numbers (experimental, 2026-10-27) | developmentonly |
| 671 | `citadel_damage_text_follow_healthbar_scale` | `false` | `true` | Preferences / 3.1 Enemy health numbers and damage numbers (experimental, 2026-10-27) | developmentonly |
| 674 | `lb_enable_stationary_lights` | `false` | `true` | Preferences / 4. Lighting & Shadows | cheat, developmentonly, gameinfo_cannot_override |
| 679 | `panorama_max_fps` | `30` | (not in dump) | Preferences / 5. FPS Caps & Minimized Throttling | absent from captured dump; status unresolved |
| 680 | `panorama_max_overlay_fps` | `30` | (not in dump) | Preferences / 5. FPS Caps & Minimized Throttling | absent from captured dump; status unresolved |
| 685 | `citadel_camera_use_vmdl_flatten_horizontal` | `false` | `true` | Preferences / 6. Camera Tweaks | developmentonly |
| 686 | `citadel_camera_wobble_disable` | `true` | `false` | Preferences / 6. Camera Tweaks | developmentonly |
| 687 | `citadel_melee_shake_amplitude` | `0` | `0.55` | Preferences / 6. Camera Tweaks | developmentonly, gamedll-only registration |
| 688 | `citadel_melee_shake_duration` | `0` | `0.1` | Preferences / 6. Camera Tweaks | developmentonly, gamedll-only registration |
| 689 | `engine_accurate_input_processing_delta_time` | `true` | `false` | Preferences / 6. Camera Tweaks | developmentonly |
| 690 | `r_citadel_clip_sphere_min_opacity` | `0` | `0.4` | Preferences / 6. Camera Tweaks | cheat, developmentonly |
| 693 | `cam_idealdelta` | `0` | `4` | Preferences / 7. Camera Responsivity Tweaks | archive |
| 694 | `cam_ideallag` | `0` | `4` | Preferences / 7. Camera Responsivity Tweaks | archive |
| 695 | `citadel_camera_height` | `0` | `63` | Preferences / 7. Camera Responsivity Tweaks | cheat |
| 696 | `citadel_camera_height_ceiling_distance` | `0` | (not in dump) | Preferences / 7. Camera Responsivity Tweaks | absent from captured dump; status unresolved |
| 697 | `citadel_camera_listening_offset` | `-1` | `0` | Preferences / 7. Camera Responsivity Tweaks | developmentonly |
| 698 | `citadel_camera_pitch_default` | `0` | `20` | Preferences / 7. Camera Responsivity Tweaks | developmentonly |
| 699 | `citadel_stuck_camera_trace_extra_length` | `0` | `100` | Preferences / 7. Camera Responsivity Tweaks | replicated, cheat |
| 700 | `citadel_tightcamera_alternative` | `1` | `1.3` | Preferences / 7. Camera Responsivity Tweaks | archive |
| 701 | `nav_edit_use_camera` | `0` | `true` | Preferences / 7. Camera Responsivity Tweaks | cheat, gamedll-only registration |
| 704 | `r_texture_budget_threshold` | `0.7` | `0.9` | Preferences / 8. Texture Quality | developmentonly |
| 705 | `r_texture_budget_update_period` | `0.5` | `0.1` | Preferences / 8. Texture Quality | developmentonly |
| 706 | `r_texture_stream_mip_bias` | `1` | `0` | Preferences / 8. Texture Quality | developmentonly |
| 707 | `r_texturefilteringquality` | `0` | `1` | Preferences / 8. Texture Quality | developmentonly |
| 710 | `thread_pool_option` | `4` | `-1` | IMPORTANT |  |
| 725 | `citadel_unit_status_healthbar_highlight_speed` | `999` | `2` | UI | developmentonly |
| 727 | `panorama_allow_transitions` | `false` | `true` | UI | developmentonly |
| 728 | `panorama_disable_blur` | `true` | `false` | UI | developmentonly |
| 733 | `lb_barnlight_shadowmap_scale` | `0` | `1` | Shadows |  |
| 734 | `lb_csm_cascade_size_override` | `1` | `-1` | Shadows | developmentonly |
| 735 | `lb_csm_draw_alpha_tested` | `0` | `true` | Shadows | developmentonly |
| 736 | `lb_csm_draw_translucent` | `0` | `true` | Shadows | developmentonly |
| 737 | `lb_csm_override_staticgeo_cascades` | `true` | `false` | Shadows | developmentonly |
| 738 | `lb_csm_override_staticgeo_cascades_value` | `true` | `-1` | Shadows | developmentonly |
| 739 | `lb_dynamic_shadow_resolution_base` | `16` | `1024` | Shadows | developmentonly |
| 740 | `lb_enable_shadow_casting` | `0` | `true` | Shadows | developmentonly |
| 741 | `lb_ssss_samples` | `0` | `11` | Shadows | developmentonly |
| 742 | `lb_sun_csm_size_cull_threshold_texels` | `60` | `10` | Shadows | developmentonly |
| 744 | `r_citadel_shadow_quality` | `0` | `1` | Shadows | developmentonly |
| 745 | `r_size_cull_threshold_shadow` | `2.4` | `0.2` | Shadows | cheat |
| 747 | `sparseshadowtree_enable_rendering` | `0` | `true` | Shadows | developmentonly |
| 750 | `cl_retire_low_priority_lights` | `1` | `false` | Lighting | developmentonly |
| 751 | `mat_async_shader_load` | `1` | (not in dump) | Lighting | absent from captured dump; status unresolved |
| 752 | `mat_max_lighting_complexity` | `0` | `8` | Lighting | cheat |
| 753 | `r_citadel_ssao_quality` | `0` | `3` | Lighting | developmentonly |
| 754 | `r_citadel_ssao_thin_occluder_compensation` | `0` | (not in dump) | Lighting | absent from captured dump; status unresolved |
| 755 | `r_citadel_sun_shadow_slope_scale_depth_bias` | `0` | `3.54` | Lighting | developmentonly |
| 757 | `r_lightmap_bicubic_filtering` | `1` | (not in dump) | Lighting | absent from captured dump; status unresolved |
| 758 | `r_lightmap_size` | `2048` | `65536` | Lighting | developmentonly |
| 759 | `r_lightmap_size_directional_irradiance` | `0` | `-1` | Lighting | developmentonly |
| 760 | `r_multiscattering` | `1` | (not in dump) | Lighting | absent from captured dump; status unresolved |
| 761 | `r_rendersun` | `0` | `true` | Lighting | cheat |
| 762 | `r_ssao` | `0` | `true` | Lighting | developmentonly |
| 763 | `r_ssao_strength` | `0` | `1.2` | Lighting | developmentonly |
| 767 | `cl_ragdoll_limit` | `0` | `20` | Ragdolls | archive |
| 770 | `cl_fasttempentcollision` | `1000` | `5` | Models | developmentonly |
| 771 | `cloth_sim_on_tick` | `0` | `true` | Models | developmentonly |
| 772 | `enable_boneflex` | `0` | `true` | Models | archive |
| 774 | `ik_final_fixup_enable` | `0` | `true` | Models | replicated, developmentonly |
| 775 | `props_break_max_pieces_perframe` | `0` | `16` | Models | replicated, developmentonly |
| 778 | `cl_show_splashes` | `0` | `true` | Visual Clarity | developmentonly |
| 780 | `r_character_decal_resolution` | `4` | `1024` | Visual Clarity | developmentonly |
| 781 | `r_depth_of_field` | `0` | `true` | Visual Clarity | developmentonly |
| 782 | `r_effects_bloom` | `0` | `true` | Visual Clarity | developmentonly |
| 784 | `sc_clutter_enable` | `false` | `true` | Visual Clarity | developmentonly |
| 785 | `violence_ablood` | `0` | `true` | Visual Clarity | archive |
| 786 | `violence_agibs` | `0` | `true` | Visual Clarity | archive |
| 787 | `violence_hblood` | `0` | `true` | Visual Clarity | archive |
| 788 | `violence_hgibs` | `0` | `true` | Visual Clarity | archive |
| 789 | `volume_fog_intermediate_textures_hdr` | `false` | `true` | Visual Clarity | developmentonly |
| 813 | `cl_particle_fallback_base` | `5` | `0` | Particles | developmentonly |
| 814 | `cl_particle_fallback_multiplier` | `10` | `0` | Particles | developmentonly |
| 815 | `cl_particle_sim_fallback_base_multiplier` | `100` | `5` | Particles | developmentonly |
| 816 | `cl_particle_sim_fallback_threshold_ms` | `1` | `6` | Particles | developmentonly |
| 817 | `r_citadel_disable_particle_lights` | `true` | `false` | Particles |  |
| 818 | `r_citadel_screenspace_particles_full_res` | `true` | (not in dump) | Particles | absent from captured dump; status unresolved |
| 819 | `r_draw_particle_children_with_parents` | `1` | `-1` | Particles | cheat |
| 820 | `r_limit_particle_job_duration` | `true` | `false` | Particles | developmentonly |
| 823 | `r_particle_fixedrandomseeds` | `true` | `false` | Particles | developmentonly |
| 824 | `r_particle_max_texture_layers` | `4` | `-1` | Particles | developmentonly |
| 826 | `r_particle_model_per_thread_count` | `64` | `32` | Particles | developmentonly |
| 827 | `r_particle_skip_postsim` | `true` | `false` | Particles | developmentonly |
| 828 | `r_physics_particle_op_spawn_scale` | `0` | `1` | Particles | developmentonly |
| 829 | `r_update_particles_on_render_only_frames` | `true` | `false` | Particles | developmentonly |
| 830 | `r_world_wind_strength` | `0` | `40` | Particles | developmentonly |
| 837 | `sc_aggregate_bvh_threshold` | `256` | `128` | Lod & Culling | developmentonly |
| 838 | `sc_allow_dithered_lod` | `false` | `true` | Lod & Culling | developmentonly |
| 839 | `sc_instanced_mesh_motion_vectors` | `0` | `true` | Lod & Culling | developmentonly |
| 840 | `sc_instanced_mesh_size_cull_bias_shadow` | `10` | `2` | Lod & Culling | developmentonly |
| 841 | `sc_layer_batch_threshold` | `256` | `128` | Lod & Culling | developmentonly |
| 842 | `sc_layer_batch_threshold_fullsort` | `120` | `80` | Lod & Culling | developmentonly, stock assignments: 20, duplicate assignments; runtime precedence unverified |
| 850 | `citadel_video_preset` | `9` | `3` | Rendering Stuff | archive |
| 852 | `r_vma_defrag_algorithm` | `0` | `1` | Rendering Stuff | developmentonly |
| 853 | `rtx_dynamic_blas` | `false` | `true` | Rendering Stuff | developmentonly |
| 855 | `rtx_force_default_hitgroup` | `true` | `false` | Rendering Stuff | developmentonly |
| 856 | `rtx_texture_resolution` | `64` | `512` | Rendering Stuff | developmentonly |
| 857 | `sc_instanced_mesh_opaque_fade` | `false` | `true` | Rendering Stuff | developmentonly |
| 861 | `snd_steamaudio_max_occlusion_samples` | `32` | `64` | Sound | cheat |
| 862 | `snd_steamaudio_num_diffuse_samples` | `512` | `2048` | Sound | cheat |
| 869 | `cc_captiontrace` | `0` | `1` | Misc | developmentonly |
| 870 | `citadel_bullet_shot_offset_fade_time` | `0` | `0.5` | Misc | developmentonly |
| 871 | `citadel_show_survey` | `true` | `false` | Misc | developmentonly |
| 872 | `citadel_test_ranked_summary` | `true` | (not in dump) | Misc | absent from captured dump; status unresolved |
| 873 | `cl_batch_entity_list_ops_during_latch` | `true` | `false` | Misc | developmentonly |
| 874 | `cl_enable_eye_occlusion` | `false` | (not in dump) | Misc | absent from captured dump; status unresolved |
| 875 | `cl_generate_postdataupdatepreserved` | `false` | `true` | Misc | developmentonly |
| 878 | `csm_viewmodel_farz` | `1` | (not in dump) | Misc | absent from captured dump; status unresolved |
| 879 | `csm_viewmodel_max_shadow_dist` | `1` | `21` | Misc | cheat |
| 880 | `csm_viewmodel_max_visible_dist` | `1` | `1000` | Misc | cheat |
| 881 | `csm_viewmodel_nearz` | `512` | `0.5` | Misc | cheat |
| 883 | `default_fov` | `0` | `70` | Misc | cheat |
| 884 | `engine_max_ticks_to_simulate` | `2` | `-1` | Misc | developmentonly |
| 885 | `r_async_compute_fog` | `true` | (not in dump) | Misc | absent from captured dump; status unresolved |
| 886 | `r_citadel_depth_prepass_dynamic_objects` | `false` | (not in dump) | Misc | absent from captured dump; status unresolved |
| 888 | `r_citadel_gpu_preview_denoise_passes` | `0` | `3` | Misc | developmentonly |
| 889 | `r_drawropes` | `false` | `true` | Misc | cheat |
| 890 | `r_drawtracers_firstperson` | `false` | `true` | Misc | archive |
| 891 | `r_drawviewmodel` | `false` | `true` | Misc | cheat |
| 893 | `r_hair_ao` | `0` | `true` | Misc | developmentonly |
| 896 | `r_particle_model_new8` | `false` | `true` | Misc | developmentonly |
| 897 | `r_particle_newinput` | `true` | `false` | Misc | developmentonly |
| 898 | `r_pixelvisibility_partial` | `false` | `true` | Misc | cheat |
| 899 | `r_render_hair` | `false` | `true` | Misc | cheat, developmentonly |
| 900 | `r_renderdoc_auto_shader_pdbs` | `false` | `true` | Misc | developmentonly |
| 901 | `r_skip_precache_validation_check` | `true` | `false` | Misc | developmentonly |
| 902 | `r_strip_invisible_during_sceneobject_update` | `1` | `false` | Misc | developmentonly |
| 903 | `sparseshadowtree_leaf_precision_viewmodel` | `0` | `0.0005` | Misc | developmentonly |
| 904 | `viewmodel_fov` | `0` | `54` | Misc | cheat |
| 907 | `r_grass_end_fade` | `0` | `3000` | Grass | developmentonly |
| 908 | `r_grass_quality` | `0` | `2` | Grass | developmentonly |
| 909 | `r_grass_start_fade` | `0` | `2000` | Grass | developmentonly |
| 912 | `cl_simulate_dormant_entities` | `false` | `true` | Creep AI | developmentonly |
| 915 | `audio_enable_spawn_mask_mix_layer` | `false` | `true` | Audio | developmentonly |
| 916 | `audio_enable_vmix_mastering` | `false` | `true` | Audio | cheat |
| 917 | `audio_viewing_damage_decay_time` | `0` | `3` | Audio | developmentonly |
| 918 | `audio_viewing_damage_hold_time` | `0` | `3` | Audio | developmentonly |
| 920 | `snd_diffusor_simd` | `true` | `false` | Audio | developmentonly |
| 921 | `snd_enable_subgraph_corenull_passthrough` | `false` | `true` | Audio | developmentonly |
| 922 | `snd_mixahead` | `0.01` | `0.001` | Audio | archive |
| 924 | `snd_steamaudio_num_threads` | `4` | `2` | Audio | cheat |
| 925 | `snd_steamaudio_reverb_order_rendering` | `0` | `1` | Audio | developmentonly |
| 931 | `csm_cascade0_override_dist` | `0` | `-1` | Csm Shadows | cheat |
| 932 | `csm_cascade1_override_dist` | `0` | `-1` | Csm Shadows | cheat |
| 933 | `csm_cascade2_override_dist` | `0` | `-1` | Csm Shadows | cheat |
| 934 | `csm_cascade3_override_dist` | `0` | `-1` | Csm Shadows | cheat |
| 935 | `csm_max_dist_between_caster_and_receiver` | `0` | `15000` | Csm Shadows | cheat |
| 936 | `csm_max_num_cascades_override` | `2` | `-1` | Csm Shadows | developmentonly |
| 937 | `csm_max_visible_dist` | `0` | `7500` | Csm Shadows | cheat |
| 938 | `csm_res_override_0` | `1` | `0` | Csm Shadows | cheat |
| 939 | `csm_res_override_1` | `1` | `0` | Csm Shadows | cheat |
| 940 | `csm_res_override_2` | `1` | `0` | Csm Shadows | cheat |
| 941 | `csm_res_override_3` | `1` | `0` | Csm Shadows | cheat |
| 1006 | `fog_enable` | `false` | `true` | Convars You Shouldn't/Can't Mess With But I Want to Maintain the Documentation | cheat |
| 1007 | `volume_fog_enable_jitter` | `false` | `true` | Convars You Shouldn't/Can't Mess With But I Want to Maintain the Documentation | cheat |
| 1026 | `citadel_npc_force_animate_every_tick` | `false` | (not in dump) | Commands we cannot change but I want to maintain documentation for | absent from captured dump; status unresolved |
| 1036 | `ai_async_queue_max_jobs` | `1` | `-1` | ai_ Commands | developmentonly, gamedll-only registration |
| 1037 | `citadel_ai_path_pathing_time_ms_per_tick` | `20` | `0.5` | ai_ Commands | developmentonly, gamedll-only registration |
| 1038 | `ai_foot_sweep_enable` | `false` | `true` | ai_ Commands | developmentonly, gamedll-only registration |
| 1039 | `ai_gather_conditions_async` | `true` | `false` | ai_ Commands | developmentonly, gamedll-only registration |
| 1040 | `ai_lod_auto_enabled` | `true` | `false` | ai_ Commands | developmentonly, gamedll-only registration |
| 1041 | `ai_strong_optimizations_no_checkstand` | `1` | `false` | ai_ Commands | developmentonly, gamedll-only registration |
| 1042 | `ai_think_interval` | `0.3` | `0.1` | ai_ Commands | developmentonly, gamedll-only registration |
| 1043 | `ai_think_interval_lod_low` | `1` | `0.5` | ai_ Commands | developmentonly, gamedll-only registration |
| 1044 | `ai_think_interval_lod_med` | `0.4` | `0.25` | ai_ Commands | developmentonly, gamedll-only registration |
| 1045 | `ai_think_interval_lod_very_low` | `2` | `1` | ai_ Commands | developmentonly, gamedll-only registration |
| 1046 | `ai_use_async_ragdoll_fixup` | `true` | `false` | ai_ Commands | developmentonly, gamedll-only registration |
| 1047 | `ai_motor_max_state_time_active` | `0` | `6` | ai_ Commands | cheat, gamedll-only registration |
| 1050 | `citadel_action_refresh_interval` | `0.11` | `0.1` | citadel_ Commands | developmentonly |
| 1051 | `citadel_damage_indicator_height` | `10` | `120` | citadel_ Commands | developmentonly |
| 1052 | `citadel_damage_indicator_radius` | `1` | `300` | citadel_ Commands | developmentonly |
| 1053 | `citadel_damage_indicator_width` | `10` | `120` | citadel_ Commands | developmentonly |
| 1054 | `citadel_enable_new_ping_particle` | `true` | (not in dump) | citadel_ Commands | absent from captured dump; status unresolved |
| 1055 | `citadel_minimap_overlap_scan_distance` | `0` | `12.5` | citadel_ Commands |  |
| 1056 | `citadel_player_outline_enemies` | `false` | `true` | citadel_ Commands | developmentonly, gameinfo_cannot_override |
| 1057 | `citadel_portrait_unit_ag2_enable` | `false` | (not in dump) | citadel_ Commands | absent from captured dump; status unresolved |
| 1061 | `cl_phys_animated_hierarchy` | `false` | `true` | cl_ Commands | developmentonly |
| 1062 | `cl_phys_networked_start_sleep` | `true` | `false` | cl_ Commands | developmentonly |
| 1064 | `cl_ragdoll_default_scale` | `0` | `1` | cl_ Commands | developmentonly |
| 1067 | `lb_allow_time_sliced_shadow_map_rendering` | `false` | (not in dump) | lb_ Commands | absent from captured dump; status unresolved |
| 1068 | `lb_bin_slices` | `0` | `8192` | lb_ Commands | developmentonly |
| 1069 | `lb_csm_cross_fade_override` | `0` | `-1` | lb_ Commands | developmentonly |
| 1070 | `lb_csm_distance_fade_override` | `0` | `-1` | lb_ Commands | developmentonly |
| 1071 | `lb_csm_receiver_plane_depth_bias` | `0` | `0.000015` | lb_ Commands | developmentonly |
| 1072 | `lb_csm_receiver_plane_depth_bias_transmissive_backface` | `0` | `0.00015` | lb_ Commands | developmentonly |
| 1073 | `lb_cubemap_normalization_roughness_begin` | `0.01` | `0.1` | lb_ Commands | developmentonly |
| 1074 | `lb_dynamic_shadow_penumbra` | `false` | `true` | lb_ Commands | developmentonly |
| 1075 | `lb_dynamic_shadow_resolution_quantization` | `8` | `64` | lb_ Commands | developmentonly |
| 1076 | `lb_enable_fog_mixed_shadows` | `false` | `true` | lb_ Commands | cheat, developmentonly, gameinfo_cannot_override |
| 1077 | `lb_enable_lights` | `0` | `true` | lb_ Commands | cheat, developmentonly, gameinfo_cannot_override |
| 1078 | `lb_enable_newsum` | `false` | (not in dump) | lb_ Commands | absent from captured dump; status unresolved |
| 1079 | `lb_max_visible_barn_lights_override` | `1` | `-1` | lb_ Commands | cheat, developmentonly, gameinfo_cannot_override |
| 1080 | `lb_mixed_shadows` | `false` | `true` | lb_ Commands | cheat, developmentonly, gameinfo_cannot_override |
| 1081 | `lb_precomputed_shadowmap_enable` | `false` | `true` | lb_ Commands | developmentonly |
| 1082 | `lb_shadow_map_cull_empty_mixed` | `true` | `false` | lb_ Commands | cheat, gameinfo_cannot_override |
| 1083 | `lb_shadow_texture_height_override` | `16` | `-1` | lb_ Commands | developmentonly |
| 1084 | `lb_shadow_texture_width_override` | `16` | `-1` | lb_ Commands | developmentonly |
| 1087 | `r_aoproxy_cull_dist` | `0.01` | `12` | r_ Commands | developmentonly |
| 1088 | `r_arealights` | `false` | (not in dump) | r_ Commands | absent from captured dump; status unresolved |
| 1089 | `r_character_decal_monitor_render_res` | `64` | `512` | r_ Commands | developmentonly |
| 1091 | `r_citadel_fog_quality` | `0` | `1` | r_ Commands | developmentonly |
| 1092 | `r_citadel_fsr_enable_mip_bias` | `false` | `true` | r_ Commands | developmentonly |
| 1093 | `r_citadel_shadowdb` | `8` | `2048` | r_ Commands | developmentonly |
| 1094 | `r_citadel_ssao_denoise_passes` | `0` | (not in dump) | r_ Commands | absent from captured dump; status unresolved |
| 1095 | `r_citadel_ssao_radius` | `0` | (not in dump) | r_ Commands | absent from captured dump; status unresolved |
| 1096 | `r_enable_cubemap_fog` | `false` | `true` | r_ Commands | cheat, developmentonly, gameinfo_cannot_override |
| 1097 | `r_enable_gradient_fog` | `false` | `true` | r_ Commands | cheat, developmentonly, gameinfo_cannot_override |
| 1098 | `r_enable_volume_fog` | `false` | `true` | r_ Commands | cheat, developmentonly, gameinfo_cannot_override |
| 1099 | `r_hair_indirect_transmittance` | `false` | `true` | r_ Commands | developmentonly |
| 1100 | `r_hair_shadowtile` | `false` | `true` | r_ Commands | developmentonly |
| 1101 | `r_haircull_percent` | `100` | `-1` | r_ Commands | cheat, developmentonly |
| 1102 | `r_impacts_alt_orientation` | `false` | `true` | r_ Commands | developmentonly |
| 1103 | `r_late_particle_job_sync` | `1` | `false` | r_ Commands | developmentonly |
| 1104 | `r_monitor_3dskybox` | `0` | `true` | r_ Commands | developmentonly |
| 1105 | `r_morphing_enabled` | `false` | `true` | r_ Commands | cheat |
| 1106 | `r_ropetranslucent` | `false` | `true` | r_ Commands | developmentonly |
| 1107 | `r_smooth_morph_normals` | `false` | `true` | r_ Commands |  |
| 1108 | `r_ssao_blur` | `false` | `true` | r_ Commands | developmentonly |
| 1110 | `r_texture_lod_scale` | `8` | `1` | r_ Commands | cheat, gameinfo_cannot_override |
| 1112 | `r_texture_pool_reduce_rate` | `512` | `256` | r_ Commands | developmentonly |
| 1113 | `r_texture_pool_size` | `6400` | `1600` | r_ Commands | developmentonly |
| 1115 | `r_texture_stream_resolution_bias` | `0.01` | (not in dump) | r_ Commands | absent from captured dump; status unresolved |
| 1116 | `r_world_wind_frequency_grass` | `0` | `0.03` | r_ Commands | developmentonly |
| 1117 | `r_world_wind_frequency_trees` | `0` | `0.003` | r_ Commands | developmentonly |
| 1121 | `rope_collide` | `0` | `1` | rope_ Commands | developmentonly |
| 1122 | `rope_smooth_enlarge` | `0` | `1.4` | rope_ Commands | developmentonly |
| 1123 | `rope_smooth_maxalpha` | `0` | `0.5` | rope_ Commands | developmentonly |
| 1124 | `rope_smooth_maxalphawidth` | `0` | `1.75` | rope_ Commands | developmentonly |
| 1125 | `rope_smooth_minalpha` | `0` | `0.2` | rope_ Commands | developmentonly |
| 1126 | `rope_smooth_minwidth` | `0` | `0.3` | rope_ Commands | developmentonly |
| 1127 | `rope_subdiv` | `0` | `2` | rope_ Commands | developmentonly |
| 1128 | `rope_wind_dist` | `0` | `1000` | rope_ Commands | developmentonly |
| 1131 | `sc_aggregate_gpu_vis_culling` | `true` | (not in dump) | sc_ Commands | absent from captured dump; status unresolved |
| 1133 | `sc_clutter_density_full_size` | `0.5` | `0.0075` | sc_ Commands | developmentonly |
| 1134 | `sc_clutter_density_none_size` | `1` | `0.0035` | sc_ Commands | developmentonly |
| 1135 | `sc_disable_spotlight_shadows` | `1` | `false` | sc_ Commands | cheat, gameinfo_cannot_override |
| 1136 | `sc_dithered_lod_transition_amt` | `0` | `0.075` | sc_ Commands | developmentonly |
| 1137 | `sc_hdr_enabled_override` | `0` | `-1` | sc_ Commands | developmentonly |
| 1138 | `sc_instanced_mesh_enable` | `false` | `true` | sc_ Commands | cheat, developmentonly |
| 1139 | `sc_instanced_mesh_gpu_density_culling` | `false` | `true` | sc_ Commands | developmentonly |
| 1140 | `sc_max_framebuffer_copies_per_layer` | `0` | `1` | sc_ Commands | developmentonly |
| 1143 | `r_citadel_shader_quality` | `0` | `2` | Misc Testing Commands | developmentonly |
| 1146 | `con_enable` | `true` | `false` | Misc Testing Commands | archive |
| 1147 | `dsd_slow_cpu` | `1` | (not in dump) | Misc Testing Commands | absent from captured dump; status unresolved |
| 1148 | `dsp_volume` | `0` | `0.8` | Misc Testing Commands | archive |
| 1149 | `fx_drawmetalspark` | `false` | `true` | Misc Testing Commands | developmentonly |
| 1150 | `mat_tonemap_bloom_scale` | `0` | `-1` | Misc Testing Commands | cheat |
| 1151 | `minimap_update_rate_hz` | `10` | `30` | Misc Testing Commands | developmentonly, gamedll-only registration |
| 1152 | `nav_obstruction_async_update` | `true` | `false` | Misc Testing Commands | developmentonly, gamedll-only registration |
| 1153 | `panorama_transition_time_factor` | `2` | `1` | Misc Testing Commands | developmentonly |
| 1154 | `snd_steamaudio_ir_duration` | `1.0` | `2` | Misc Testing Commands | cheat |
| 1155 | `snd_steamaudio_reverb_update_rate` | `10` | `30` | Misc Testing Commands | developmentonly |
| 1157 | `sv_hide_ent_in_pvs` | `1` | `-1` | Misc Testing Commands | developmentonly, gamedll-only registration |
| 1158 | `sv_remove_ent_from_pvs` | `1` | `0` | Misc Testing Commands | developmentonly, gamedll-only registration |
| 1159 | `tv_enable_delta_frames` | `false` | `true` | Misc Testing Commands |  |
| 1160 | `update_voices_low_priority` | `true` | `false` | Misc Testing Commands | developmentonly |
| 1161 | `vis_sunlight_enable` | `false` | `true` | Misc Testing Commands | cheat, developmentonly |
| 1162 | `wind_system_default_resolution_xy` | `0` | `256` | Misc Testing Commands | developmentonly |
| 1163 | `wind_system_temporal_smoothing` | `false` | `true` | Misc Testing Commands | developmentonly |
| 1264 | `fps_max` | `0` | `120` | Valve stock tail | archive, stock assignments: 400 |

## Assignments matching Valve stock (64)

Set to the same value in Valve's stock `gameinfo.gi`, so these declarations are inherited from stock. They differ from the dump default; their runtime value still
depends on startup processing and other authorities.

| Line | Convar | Stable | Valve default | Group | Flags |
| ---: | --- | --- | --- | --- | --- |
| 811 | `cl_aggregate_particles` | `true` | `false` | Particles | developmentonly, duplicate assignments; runtime precedence unverified |
| 822 | `r_particle_batch_collections` | `true` | `false` | Particles | developmentonly, duplicate assignments; runtime precedence unverified |
| 876 | `cl_interp_parallel` | `true` | `false` | Misc | developmentonly, duplicate assignments; runtime precedence unverified |
| 1177 | `sv_minrate` | `133120` | `5000` | Valve stock tail / Networking - General | replicated |
| 1178 | `sv_maxunlag` | `0.500` | `1` | Valve stock tail / Networking - General | gamedll-only registration |
| 1179 | `sv_maxunlag_player` | `0.200` | `-1` | Valve stock tail / Networking - General | gamedll-only registration |
| 1180 | `sv_lagcomp_filterbyviewangle` | `false` | `true` | Valve stock tail / Networking - General | cheat, gamedll-only registration |
| 1181 | `cl_usesocketsforloopback` | `1` | `false` | Valve stock tail / Networking - General | developmentonly |
| 1182 | `cl_poll_network_early` | `0` | `true` | Valve stock tail / Networking - General |  |
| 1183 | `cq_buffer_bloat_msecs_max` | `120` | `150` | Valve stock tail / Networking - General | replicated |
| 1187 | `cl_tickpacket_desired_queuelength` | `1` | `0` | Valve stock tail / Networking - Induced latency (pred offset) |  |
| 1188 | `cl_async_usercmd_send_disabled_recvmargin_min` | `0.5` | (not in dump) | Valve stock tail / Networking - Induced latency (pred offset) | absent from captured dump; status unresolved |
| 1189 | `cl_clock_buffer_ticks` | `1` | `0` | Valve stock tail / Networking - Induced latency (pred offset) | developmentonly |
| 1190 | `cl_interp_ratio` | `0` | `2` | Valve stock tail / Networking - Induced latency (pred offset) |  |
| 1191 | `cl_async_usercmd_send` | `false` | `true` | Valve stock tail / Networking - Induced latency (pred offset) | developmentonly |
| 1194 | `nav_gen_connect_dist_a` | `2.0` | `1` | Valve stock tail / Nav gen | cheat, gamedll-only registration |
| 1197 | `panorama_classes_perf_warning_threshold_ms` | `0.75` | (not in dump) | Valve stock tail / Spew warning when adding/removing classes to/from the top of the hierarchy | absent from captured dump; status unresolved |
| 1200 | `panorama_js_minidumps` | `1` | `false` | Valve stock tail / Panorama - enable minidumps on JS exceptions | developmentonly |
| 1202 | `panorama_disable_render_target_cache` | `0` | `true` | Valve stock tail / Enable the render target cache optimization | developmentonly |
| 1208 | `snd_steamaudio_load_reverb_data` | `0` | `true` | Valve stock tail / Steam audio loading data | developmentonly |
| 1209 | `snd_steamaudio_load_pathing_data` | `0` | `true` | Valve stock tail / Steam audio loading data | developmentonly |
| 1210 | `snd_steamaudio_load_occlusion_data` | `0` | `true` | Valve stock tail / Steam audio loading data | developmentonly |
| 1212 | `snd_steamaudio_load_materials_data` | `0` | `true` | Valve stock tail / Steam audio loading data | developmentonly |
| 1217 | `snd_steamaudio_pathing_order` | `3` | `1` | Valve stock tail / Steam Audio project specific convars | cheat |
| 1218 | `snd_steamaudio_pathing_order_rendering` | `3` | `1` | Valve stock tail / Steam Audio project specific convars | cheat |
| 1221 | `snd_steamaudio_reverb_level_db` | `-6` | `-3` | Valve stock tail / Steam Audio project specific convars |  |
| 1224 | `snd_steamaudio_max_probes_customdata_dimensions` | `100000` | `4294967295` | Valve stock tail / Steam Audio project specific convars | developmentonly |
| 1226 | `snd_steamaudio_baked_dimensions_probelookup_usealternate` | `1` | `false` | Valve stock tail / Steam Audio project specific convars | developmentonly |
| 1228 | `snd_steamaudio_custombake_dimensions_outsidefield_bake_enabled` | `0` | `true` | Valve stock tail / Steam Audio project specific convars | developmentonly |
| 1229 | `snd_steamaudio_custombake_dimensions_smallsizefield_bake_enabled` | `0` | `true` | Valve stock tail / Steam Audio project specific convars | developmentonly |
| 1230 | `snd_steamaudio_dimensions_max_ray_length` | `2500` | `0` | Valve stock tail / Steam Audio project specific convars | developmentonly |
| 1231 | `cl_disconnect_soundevent` | `citadel.convar.stop_all_game_layer_soundevents` | `core.stop_all_soundevents` | Valve stock tail / Steam Audio project specific convars | developmentonly |
| 1232 | `snd_event_browser_default_stack` | `citadel_default_3d` | (not in dump) | Valve stock tail / Steam Audio project specific convars | absent from captured dump; status unresolved |
| 1235 | `voice_in_process` | `1` | `false` | Valve stock tail / voip | developmentonly |
| 1238 | `snd_report_audio_nan` | `1` | `false` | Valve stock tail / Sound debugging |  |
| 1241 | `snd_sos_max_event_base_depth` | `10` | `4` | Valve stock tail / Audio system settings | developmentonly |
| 1242 | `sos_use_guid_filter` | `1` | `false` | Valve stock tail / Audio system settings | replicated, developmentonly |
| 1251 | `voice_input_stallout` | `0.5` | `2` | Valve stock tail |  |
| 1253 | `audio_enclosure_calc_enabled` | `0` | `true` | Valve stock tail | replicated, developmentonly |
| 1255 | `sc_layer_batch_threshold_fullsort` | `20` | `80` | Valve stock tail | developmentonly, duplicate assignments; runtime precedence unverified |
| 1258 | `iv_parallel_restore` | `1` | `false` | Valve stock tail / Perf/Parallelism | developmentonly |
| 1261 | `disable_source_soundscape_trace` | `1` | `false` | Valve stock tail / For perf reasons, since we don't use source-based DSP | developmentonly, gamedll-only registration |
| 1267 | `in_button_double_press_window` | `0.3` | `0.22` | Valve stock tail | replicated, developmentonly |
| 1270 | `snd_ui_positional` | `1` | `false` | Valve stock tail / Convars that control spatialization of UI audio | cheat, developmentonly, duplicate assignments; runtime precedence unverified |
| 1271 | `snd_ui_spatialization_spread` | `2.4` | `1` | Valve stock tail / Convars that control spatialization of UI audio | cheat, developmentonly |
| 1274 | `snd_envelope_rate` | `100.0` | `0.9` | Valve stock tail / sound volume rate change limiting | cheat |
| 1275 | `snd_soundmixer_update_maximum_frame_rate` | `0` | `10` | Valve stock tail / sound volume rate change limiting | cheat |
| 1289 | `cl_joystick_enabled` | `0` | `true` | Valve stock tail | archive |
| 1290 | `panorama_joystick_enabled` | `0` | `true` | Valve stock tail | archive |
| 1292 | `snd_event_browser_focus_events` | `true` | (not in dump) | Valve stock tail | absent from captured dump; status unresolved |
| 1294 | `cl_max_particle_pvs_aabb_edge_length` | `100` | `0` | Valve stock tail |  |
| 1297 | `cl_aggregate_particles` | `true` | `false` | Valve stock tail / Particles | developmentonly, duplicate assignments; runtime precedence unverified |
| 1298 | `r_particle_batch_collections` | `1` | `false` | Valve stock tail / Particles | developmentonly, duplicate assignments; runtime precedence unverified |
| 1302 | `r_add_views_in_pre_output` | `1` | `false` | Valve stock tail | developmentonly |
| 1305 | `lb_cubemap_normalization_max` | `1` | `32` | Valve stock tail / Disable Cubemap Brightening | developmentonly |
| 1307 | `update_all_keyframed_in_spatial_partition_update` | `0` | `true` | Valve stock tail | replicated, developmentonly |
| 1308 | `parallel_update_surrounding_bounds_in_spatial_partition_update` | `1` | `false` | Valve stock tail | replicated, developmentonly |
| 1309 | `always_perform_full_spatial_partition_update` | `1` | `false` | Valve stock tail | replicated, developmentonly |
| 1310 | `cl_interp_parallel` | `1` | `false` | Valve stock tail | developmentonly, duplicate assignments; runtime precedence unverified |
| 1311 | `parallel_perform_invalidate_physics` | `1` | `false` | Valve stock tail | replicated, developmentonly |
| 1314 | `phys_cull_internal_mesh_contacts` | `1` | `false` | Valve stock tail | replicated, developmentonly |
| 1315 | `cl_updaterate` | `128` | `20` | Valve stock tail | archive |
| 1316 | `sv_parallel_checktransmit` | `2` | `0` | Valve stock tail | gamedll-only registration |
| 1317 | `net_gather_child_fields_only` | `1` | `false` | Valve stock tail |  |
