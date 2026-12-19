# Simulation, particles, networking and other ConVars

[Reference index and evidence rules](../../SETTING-REFERENCE.md). Generated; edit the JSON annotations, not this file.

Research date 2026-12-19; Valve-data mirror build 6913. 134 unique setting paths.

## Contents

- [`ConVars/ai_async_queue_max_jobs`](#setting-convars-ai_async_queue_max_jobs)
- [`ConVars/ai_disable`](#setting-convars-ai_disable)
- [`ConVars/ai_disabled`](#setting-convars-ai_disabled)
- [`ConVars/ai_foot_sweep_enable`](#setting-convars-ai_foot_sweep_enable)
- [`ConVars/ai_gather_conditions_async`](#setting-convars-ai_gather_conditions_async)
- [`ConVars/ai_lod_auto_enabled`](#setting-convars-ai_lod_auto_enabled)
- [`ConVars/ai_motor_max_state_time_active`](#setting-convars-ai_motor_max_state_time_active)
- [`ConVars/ai_strong_optimizations_no_checkstand`](#setting-convars-ai_strong_optimizations_no_checkstand)
- [`ConVars/ai_think_interval`](#setting-convars-ai_think_interval)
- [`ConVars/ai_think_interval_lod_low`](#setting-convars-ai_think_interval_lod_low)
- [`ConVars/ai_think_interval_lod_med`](#setting-convars-ai_think_interval_lod_med)
- [`ConVars/ai_think_interval_lod_very_low`](#setting-convars-ai_think_interval_lod_very_low)
- [`ConVars/ai_use_async_ragdoll_fixup`](#setting-convars-ai_use_async_ragdoll_fixup)
- [`ConVars/always_perform_full_spatial_partition_update`](#setting-convars-always_perform_full_spatial_partition_update)
- [`ConVars/animgraph_enable_dirty_netvar_optimization`](#setting-convars-animgraph_enable_dirty_netvar_optimization)
- [`ConVars/animgraph_enable_parallel_op_evaluation`](#setting-convars-animgraph_enable_parallel_op_evaluation)
- [`ConVars/animgraph_enable_parallel_preupdate`](#setting-convars-animgraph_enable_parallel_preupdate)
- [`ConVars/battery_saver`](#setting-convars-battery_saver)
- [`ConVars/cam_idealdelta`](#setting-convars-cam_idealdelta)
- [`ConVars/cam_idealdist`](#setting-convars-cam_idealdist)
- [`ConVars/cam_ideallag`](#setting-convars-cam_ideallag)
- [`ConVars/cc_captiontrace`](#setting-convars-cc_captiontrace)
- [`ConVars/cl_aggregate_particles`](#setting-convars-cl_aggregate_particles)
- [`ConVars/cl_async_usercmd_send`](#setting-convars-cl_async_usercmd_send)
- [`ConVars/cl_async_usercmd_send_disabled_recvmargin_min`](#setting-convars-cl_async_usercmd_send_disabled_recvmargin_min)
- [`ConVars/cl_batch_entity_list_ops_during_latch`](#setting-convars-cl_batch_entity_list_ops_during_latch)
- [`ConVars/cl_bone_cache_optimization`](#setting-convars-cl_bone_cache_optimization)
- [`ConVars/cl_clock_buffer_ticks`](#setting-convars-cl_clock_buffer_ticks)
- [`ConVars/cl_disable_ragdolls`](#setting-convars-cl_disable_ragdolls)
- [`ConVars/cl_enable_eye_occlusion`](#setting-convars-cl_enable_eye_occlusion)
- [`ConVars/cl_fasttempentcollision`](#setting-convars-cl_fasttempentcollision)
- [`ConVars/cl_generate_postdataupdatepreserved`](#setting-convars-cl_generate_postdataupdatepreserved)
- [`ConVars/cl_input_enable_raw_keyboard`](#setting-convars-cl_input_enable_raw_keyboard)
- [`ConVars/cl_interp`](#setting-convars-cl_interp)
- [`ConVars/cl_interp_parallel`](#setting-convars-cl_interp_parallel)
- [`ConVars/cl_interp_ratio`](#setting-convars-cl_interp_ratio)
- [`ConVars/cl_max_particle_pvs_aabb_edge_length`](#setting-convars-cl_max_particle_pvs_aabb_edge_length)
- [`ConVars/cl_particle_batch_mode`](#setting-convars-cl_particle_batch_mode)
- [`ConVars/cl_particle_fallback_base`](#setting-convars-cl_particle_fallback_base)
- [`ConVars/cl_particle_fallback_multiplier`](#setting-convars-cl_particle_fallback_multiplier)
- [`ConVars/cl_particle_max_count`](#setting-convars-cl_particle_max_count)
- [`ConVars/cl_particle_sim_fallback_base_multiplier`](#setting-convars-cl_particle_sim_fallback_base_multiplier)
- [`ConVars/cl_particle_sim_fallback_threshold_ms`](#setting-convars-cl_particle_sim_fallback_threshold_ms)
- [`ConVars/cl_phys_animated_hierarchy`](#setting-convars-cl_phys_animated_hierarchy)
- [`ConVars/cl_phys_assume_fixed_tick_interval`](#setting-convars-cl_phys_assume_fixed_tick_interval)
- [`ConVars/cl_phys_enabled`](#setting-convars-cl_phys_enabled)
- [`ConVars/cl_phys_networked_start_sleep`](#setting-convars-cl_phys_networked_start_sleep)
- [`ConVars/cl_phys_sleep_enable`](#setting-convars-cl_phys_sleep_enable)
- [`ConVars/cl_poll_network_early`](#setting-convars-cl_poll_network_early)
- [`ConVars/cl_ragdoll_default_scale`](#setting-convars-cl_ragdoll_default_scale)
- [`ConVars/cl_ragdoll_limit`](#setting-convars-cl_ragdoll_limit)
- [`ConVars/cl_resend`](#setting-convars-cl_resend)
- [`ConVars/cl_retire_low_priority_lights`](#setting-convars-cl_retire_low_priority_lights)
- [`ConVars/cl_show_splashes`](#setting-convars-cl_show_splashes)
- [`ConVars/cl_simulate_dormant_entities`](#setting-convars-cl_simulate_dormant_entities)
- [`ConVars/cl_skip_update_animations`](#setting-convars-cl_skip_update_animations)
- [`ConVars/cl_smoothtime`](#setting-convars-cl_smoothtime)
- [`ConVars/cl_tickpacket_desired_queuelength`](#setting-convars-cl_tickpacket_desired_queuelength)
- [`ConVars/cl_tickpacket_recvmargin_desired`](#setting-convars-cl_tickpacket_recvmargin_desired)
- [`ConVars/cl_updaterate`](#setting-convars-cl_updaterate)
- [`ConVars/cl_usesocketsforloopback`](#setting-convars-cl_usesocketsforloopback)
- [`ConVars/closecaption`](#setting-convars-closecaption)
- [`ConVars/cloth_filter_transform_stateless`](#setting-convars-cloth_filter_transform_stateless)
- [`ConVars/cloth_sim_on_tick`](#setting-convars-cloth_sim_on_tick)
- [`ConVars/cpu_level`](#setting-convars-cpu_level)
- [`ConVars/cq_buffer_bloat_msecs_max`](#setting-convars-cq_buffer_bloat_msecs_max)
- [`ConVars/debug_draw_enable`](#setting-convars-debug_draw_enable)
- [`ConVars/dsd_slow_cpu`](#setting-convars-dsd_slow_cpu)
- [`ConVars/enable_boneflex`](#setting-convars-enable_boneflex)
- [`ConVars/enable_priority_boost`](#setting-convars-enable_priority_boost)
- [`ConVars/engine_accurate_input_processing_delta_time`](#setting-convars-engine_accurate_input_processing_delta_time)
- [`ConVars/engine_low_latency_sleep_after_client_tick`](#setting-convars-engine_low_latency_sleep_after_client_tick)
- [`ConVars/engine_max_ticks_to_simulate`](#setting-convars-engine_max_ticks_to_simulate)
- [`ConVars/ent_joint_lines`](#setting-convars-ent_joint_lines)
- [`ConVars/ent_joint_names`](#setting-convars-ent_joint_names)
- [`ConVars/fx_drawmetalspark`](#setting-convars-fx_drawmetalspark)
- [`ConVars/gpu_level`](#setting-convars-gpu_level)
- [`ConVars/gpu_mem_level`](#setting-convars-gpu_mem_level)
- [`ConVars/ik_fabrik_align_chain`](#setting-convars-ik_fabrik_align_chain)
- [`ConVars/ik_final_fixup_enable`](#setting-convars-ik_final_fixup_enable)
- [`ConVars/instant_replay`](#setting-convars-instant_replay)
- [`ConVars/iv_parallel_restore`](#setting-convars-iv_parallel_restore)
- [`ConVars/minimap_trooper_update_rate_hz`](#setting-convars-minimap_trooper_update_rate_hz)
- [`ConVars/minimap_update_rate_hz`](#setting-convars-minimap_update_rate_hz)
- [`ConVars/movement_stats_debug_draw`](#setting-convars-movement_stats_debug_draw)
- [`ConVars/music_hideout_debug_enabled`](#setting-convars-music_hideout_debug_enabled)
- [`ConVars/nav_edit_use_camera`](#setting-convars-nav_edit_use_camera)
- [`ConVars/nav_gen_connect_dist_a`](#setting-convars-nav_gen_connect_dist_a)
- [`ConVars/nav_obstruction_async_update`](#setting-convars-nav_obstruction_async_update)
- [`ConVars/net_gather_child_fields_only`](#setting-convars-net_gather_child_fields_only)
- [`ConVars/parallel_perform_invalidate_physics`](#setting-convars-parallel_perform_invalidate_physics)
- [`ConVars/parallel_update_surrounding_bounds_in_spatial_partition_update`](#setting-convars-parallel_update_surrounding_bounds_in_spatial_partition_update)
- [`ConVars/particle_cluster_nodraw`](#setting-convars-particle_cluster_nodraw)
- [`ConVars/particle_cluster_use_collision_hulls`](#setting-convars-particle_cluster_use_collision_hulls)
- [`ConVars/phys_agg_world_compounds`](#setting-convars-phys_agg_world_compounds)
- [`ConVars/phys_batch_ray_test`](#setting-convars-phys_batch_ray_test)
- [`ConVars/phys_cull_internal_mesh_contacts`](#setting-convars-phys_cull_internal_mesh_contacts)
- [`ConVars/phys_dynamic_scaling`](#setting-convars-phys_dynamic_scaling)
- [`ConVars/phys_threaded_cloth_bone_update`](#setting-convars-phys_threaded_cloth_bone_update)
- [`ConVars/phys_threaded_kinematic_bone_update`](#setting-convars-phys_threaded_kinematic_bone_update)
- [`ConVars/phys_threaded_transform_update`](#setting-convars-phys_threaded_transform_update)
- [`ConVars/props_break_max_pieces_perframe`](#setting-convars-props_break_max_pieces_perframe)
- [`ConVars/ragdoll_parallel_pose_control`](#setting-convars-ragdoll_parallel_pose_control)
- [`ConVars/rate/default`](#setting-convars-rate-default)
- [`ConVars/rate/max`](#setting-convars-rate-max)
- [`ConVars/rate/min`](#setting-convars-rate-min)
- [`ConVars/rope_collide`](#setting-convars-rope_collide)
- [`ConVars/rope_smooth_enlarge`](#setting-convars-rope_smooth_enlarge)
- [`ConVars/rope_smooth_maxalpha`](#setting-convars-rope_smooth_maxalpha)
- [`ConVars/rope_smooth_maxalphawidth`](#setting-convars-rope_smooth_maxalphawidth)
- [`ConVars/rope_smooth_minalpha`](#setting-convars-rope_smooth_minalpha)
- [`ConVars/rope_smooth_minwidth`](#setting-convars-rope_smooth_minwidth)
- [`ConVars/rope_subdiv`](#setting-convars-rope_subdiv)
- [`ConVars/rope_wind_dist`](#setting-convars-rope_wind_dist)
- [`ConVars/rtx_dynamic_blas`](#setting-convars-rtx_dynamic_blas)
- [`ConVars/rtx_dynamic_blas_caching`](#setting-convars-rtx_dynamic_blas_caching)
- [`ConVars/rtx_force_default_hitgroup`](#setting-convars-rtx_force_default_hitgroup)
- [`ConVars/rtx_texture_resolution`](#setting-convars-rtx_texture_resolution)
- [`ConVars/skeleton_instance_lod_optimization`](#setting-convars-skeleton_instance_lod_optimization)
- [`ConVars/subtick_buttons_enabled`](#setting-convars-subtick_buttons_enabled)
- [`ConVars/sv_hide_ent_in_pvs`](#setting-convars-sv_hide_ent_in_pvs)
- [`ConVars/sv_lagcomp_filterbyviewangle`](#setting-convars-sv_lagcomp_filterbyviewangle)
- [`ConVars/sv_maxunlag`](#setting-convars-sv_maxunlag)
- [`ConVars/sv_maxunlag_player`](#setting-convars-sv_maxunlag_player)
- [`ConVars/sv_minrate`](#setting-convars-sv_minrate)
- [`ConVars/sv_parallel_checktransmit`](#setting-convars-sv_parallel_checktransmit)
- [`ConVars/sv_remove_ent_from_pvs`](#setting-convars-sv_remove_ent_from_pvs)
- [`ConVars/thread_pool_option`](#setting-convars-thread_pool_option)
- [`ConVars/tv_enable_delta_frames`](#setting-convars-tv_enable_delta_frames)
- [`ConVars/update_all_keyframed_in_spatial_partition_update`](#setting-convars-update_all_keyframed_in_spatial_partition_update)
- [`ConVars/violence_ablood`](#setting-convars-violence_ablood)
- [`ConVars/violence_agibs`](#setting-convars-violence_agibs)
- [`ConVars/violence_hblood`](#setting-convars-violence_hblood)
- [`ConVars/violence_hgibs`](#setting-convars-violence_hgibs)

<a id="setting-convars-ai_async_queue_max_jobs"></a>
## `ConVars/ai_async_queue_max_jobs`

Caps AI jobs executed serially within a frame; Valve help declares -1 unlimited. The requested 1 is a scheduling/work cap, not a CPU thread count.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L1036](../../../stable-config/gameinfo.gi#L1036)) |
| Experimental | `1` (active, [L1036](../../../experimental-config/gameinfo.gi#L1036)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L1211](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1211)) |

**Valve registration:** default `-1`; bounds `not declared … not declared`; flags `developmentonly gamedll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Limit on number of jobs that will be run(serially) in a frame. - 1 = no limit

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited upstream AI experiment; not an owner-verified online client optimization.

**Benefits and trade-offs:** A lower cap may defer AI work; the effects on local-server responsiveness and load are unmeasured.

**Applicability and effectiveness:** No renderer-specific applicability found. Registered in the game/server module; a client file is not evidence of changing an online server. Local/listen-server behavior needs checking. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-ai_disable"></a>
## `ConVars/ai_disable`

A command described as bypassing AI logic to idle NPCs. The similarly named ai_disabled is separately registered as a variable.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (disabled, [L949](../../../stable-config/gameinfo.gi#L949)) |
| Experimental | `1` (disabled, [L949](../../../experimental-config/gameinfo.gi#L949)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (disabled, [L1124](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1124)) |

**[Console command](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/commands.txt)** `cheat gamedll`. Bi-passes all AI logic routines and puts all NPCs into their idle animations.  Can be used to get NPCs out of your way and to test effect of AI logic routines on frame rate

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Disabled example only. No argument handling or performance benefit established.

**Applicability and effectiveness:** The command registration supplies no variable default or range. Execution through this section is unverified. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for command registration. Execution through a value assignment remains unverified. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/commands.txt#L115).

<a id="setting-convars-ai_disabled"></a>
## `ConVars/ai_disabled`

Registered AI-disable switch with no detailed help. Upstream reports that its test value stops NPC animation; that observation is not reproduced here.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (disabled, [L950](../../../stable-config/gameinfo.gi#L950)) |
| Experimental | `1` (disabled, [L950](../../../experimental-config/gameinfo.gi#L950)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (disabled, [L1125](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1125)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `cheat clientdll gamedll replicated`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Commented only. A global AI disable could materially alter local gameplay; it is replicated and cheat flagged, not an established client optimization.

**Applicability and effectiveness:** No renderer-specific applicability found. Replicated: server authority may replace a local request online; startup assignment does not prove online value. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two cheat-flagged lines read this file's values in a local session (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)); online values are untested. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-ai_foot_sweep_enable"></a>
## `ConVars/ai_foot_sweep_enable`

The name suggests AI foot-sweep processing; Valve supplies no explanatory help in this snapshot. Exact work, conditions, and side effects are unknown.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L1038](../../../stable-config/gameinfo.gi#L1038)) |
| Experimental | `false` (active, [L1038](../../../experimental-config/gameinfo.gi#L1038)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1213](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1213)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `developmentonly gamedll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited upstream AI experiment; not an owner-verified online client optimization.

**Benefits and trade-offs:** These are game/server-module variables. Altering thinking cadence or work scheduling could change local NPC behavior or distribute server work, but a client install cannot lower a remote server’s AI workload. No performance result is established.

**Applicability and effectiveness:** No renderer-specific applicability found. Registered in the game/server module; a client file is not evidence of changing an online server. Local/listen-server behavior needs checking. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-ai_gather_conditions_async"></a>
## `ConVars/ai_gather_conditions_async`

Valve console help: Allow gathering of conditions to be done asynchronously.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L1039](../../../stable-config/gameinfo.gi#L1039)) |
| Experimental | `true` (active, [L1039](../../../experimental-config/gameinfo.gi#L1039)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L1214](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1214)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `defensive developmentonly gamedll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Allow gathering of conditions to be done asynchronously.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited upstream AI experiment; not an owner-verified online client optimization.

**Benefits and trade-offs:** These are game/server-module variables. Altering thinking cadence or work scheduling could change local NPC behavior or distribute server work, but a client install cannot lower a remote server’s AI workload. No performance result is established.

**Applicability and effectiveness:** No renderer-specific applicability found. Registered in the game/server module; a client file is not evidence of changing an online server. Local/listen-server behavior needs checking. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-ai_lod_auto_enabled"></a>
## `ConVars/ai_lod_auto_enabled`

The name suggests automatic AI level-of-detail selection; Valve supplies no explanatory help in this snapshot. Exact work, conditions, and side effects are unknown.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L1040](../../../stable-config/gameinfo.gi#L1040)) |
| Experimental | `true` (active, [L1040](../../../experimental-config/gameinfo.gi#L1040)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L1215](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1215)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `developmentonly gamedll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited upstream AI experiment; not an owner-verified online client optimization.

**Benefits and trade-offs:** These are game/server-module variables. Altering thinking cadence or work scheduling could change local NPC behavior or distribute server work, but a client install cannot lower a remote server’s AI workload. No performance result is established.

**Applicability and effectiveness:** No renderer-specific applicability found. Registered in the game/server module; a client file is not evidence of changing an online server. Local/listen-server behavior needs checking. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-ai_motor_max_state_time_active"></a>
## `ConVars/ai_motor_max_state_time_active`

Undocumented AI motor state timer registered in the game/server module with a cheat flag; default 6, requested 0.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1047](../../../stable-config/gameinfo.gi#L1047)) |
| Experimental | `0` (active, [L1047](../../../experimental-config/gameinfo.gi#L1047)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1222](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1222)) |

**Valve registration:** default `6`; bounds `not declared … not declared`; flags `cheat gamedll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Added by OptimizationLock 3.7; stable takes it with the 3.7.1 sync at the owner's request. Original individual rationale is not documented.

**Benefits and trade-offs:** A zero timer could change trooper or neutral movement on a local server. No client benefit is established for online matches.

**Applicability and effectiveness:** Registered in the game/server module; a client file is not evidence of changing an online server. Local/listen-server behavior needs checking. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two cheat-flagged lines read this file's values in a local session (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)); online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; low for semantics and applied runtime effect. Static file, dump and upstream review only (2026-10-27 sync). No in-game test or measured FPS/latency result.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/cbb70417d7585d65097e96984e05bac52e2fae06/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/Sqooky/OptimizationLock/commit/9a44475aad3cd32e51938341253bd1375dfe29c6).

<a id="setting-convars-ai_strong_optimizations_no_checkstand"></a>
## `ConVars/ai_strong_optimizations_no_checkstand`

The name suggests an AI check-stand optimization; Valve supplies no explanatory help in this snapshot. Exact work, conditions, and side effects are unknown.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L1041](../../../stable-config/gameinfo.gi#L1041)) |
| Experimental | `1` (active, [L1041](../../../experimental-config/gameinfo.gi#L1041)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L1216](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1216)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `defensive developmentonly gamedll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited upstream AI experiment; not an owner-verified online client optimization.

**Benefits and trade-offs:** These are game/server-module variables. Altering thinking cadence or work scheduling could change local NPC behavior or distribute server work, but a client install cannot lower a remote server’s AI workload. No performance result is established.

**Applicability and effectiveness:** No renderer-specific applicability found. Registered in the game/server module; a client file is not evidence of changing an online server. Local/listen-server behavior needs checking. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-ai_think_interval"></a>
## `ConVars/ai_think_interval`

Controls the interval between NPC think updates at normal AI detail. The dump gives an interval but no explicit unit, so seconds are an inference from naming and usage, not verified here.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0.3` (active, [L1042](../../../stable-config/gameinfo.gi#L1042)) |
| Experimental | `0.3` (active, [L1042](../../../experimental-config/gameinfo.gi#L1042)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0.3` (active, [L1217](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1217)) |

**Valve registration:** default `0.1`; bounds `0.01 … not declared`; flags `defensive developmentonly gamedll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Time interval between NPC thinks

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited upstream AI experiment; not an owner-verified online client optimization.

**Benefits and trade-offs:** These are game/server-module variables. Altering thinking cadence or work scheduling could change local NPC behavior or distribute server work, but a client install cannot lower a remote server’s AI workload. No performance result is established.

**Applicability and effectiveness:** No renderer-specific applicability found. Registered in the game/server module; a client file is not evidence of changing an online server. Local/listen-server behavior needs checking. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-ai_think_interval_lod_low"></a>
## `ConVars/ai_think_interval_lod_low`

Controls the interval between NPC think updates at low AI detail. The dump gives an interval but no explicit unit, so seconds are an inference from naming and usage, not verified here.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L1043](../../../stable-config/gameinfo.gi#L1043)) |
| Experimental | `1` (active, [L1043](../../../experimental-config/gameinfo.gi#L1043)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L1218](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1218)) |

**Valve registration:** default `0.5`; bounds `0.01 … not declared`; flags `defensive developmentonly gamedll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Time interval between NPC thinks when set to AI LOD low.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited upstream AI experiment; not an owner-verified online client optimization.

**Benefits and trade-offs:** These are game/server-module variables. Altering thinking cadence or work scheduling could change local NPC behavior or distribute server work, but a client install cannot lower a remote server’s AI workload. No performance result is established.

**Applicability and effectiveness:** No renderer-specific applicability found. Registered in the game/server module; a client file is not evidence of changing an online server. Local/listen-server behavior needs checking. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-ai_think_interval_lod_med"></a>
## `ConVars/ai_think_interval_lod_med`

Controls the interval between NPC think updates at medium AI detail. The dump gives an interval but no explicit unit, so seconds are an inference from naming and usage, not verified here.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0.4` (active, [L1044](../../../stable-config/gameinfo.gi#L1044)) |
| Experimental | `0.4` (active, [L1044](../../../experimental-config/gameinfo.gi#L1044)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0.4` (active, [L1219](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1219)) |

**Valve registration:** default `0.25`; bounds `0.01 … not declared`; flags `defensive developmentonly gamedll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Time interval between NPC thinks when set to AI LOD medium.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited upstream AI experiment; not an owner-verified online client optimization.

**Benefits and trade-offs:** These are game/server-module variables. Altering thinking cadence or work scheduling could change local NPC behavior or distribute server work, but a client install cannot lower a remote server’s AI workload. No performance result is established.

**Applicability and effectiveness:** No renderer-specific applicability found. Registered in the game/server module; a client file is not evidence of changing an online server. Local/listen-server behavior needs checking. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-ai_think_interval_lod_very_low"></a>
## `ConVars/ai_think_interval_lod_very_low`

Controls the interval between NPC think updates at very low AI detail. The dump gives an interval but no explicit unit, so seconds are an inference from naming and usage, not verified here.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `2` (active, [L1045](../../../stable-config/gameinfo.gi#L1045)) |
| Experimental | `2` (active, [L1045](../../../experimental-config/gameinfo.gi#L1045)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `2` (active, [L1220](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1220)) |

**Valve registration:** default `1`; bounds `0.01 … not declared`; flags `defensive developmentonly gamedll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Time interval between NPC thinks when set to AI LOD very low.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited upstream AI experiment; not an owner-verified online client optimization.

**Benefits and trade-offs:** These are game/server-module variables. Altering thinking cadence or work scheduling could change local NPC behavior or distribute server work, but a client install cannot lower a remote server’s AI workload. No performance result is established.

**Applicability and effectiveness:** No renderer-specific applicability found. Registered in the game/server module; a client file is not evidence of changing an online server. Local/listen-server behavior needs checking. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-ai_use_async_ragdoll_fixup"></a>
## `ConVars/ai_use_async_ragdoll_fixup`

The name suggests asynchronous AI ragdoll correction; Valve supplies no explanatory help in this snapshot. Exact work, conditions, and side effects are unknown.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L1046](../../../stable-config/gameinfo.gi#L1046)) |
| Experimental | `true` (active, [L1046](../../../experimental-config/gameinfo.gi#L1046)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L1221](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1221)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `developmentonly gamedll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited upstream AI experiment; not an owner-verified online client optimization.

**Benefits and trade-offs:** These are game/server-module variables. Altering thinking cadence or work scheduling could change local NPC behavior or distribute server work, but a client install cannot lower a remote server’s AI workload. No performance result is established.

**Applicability and effectiveness:** No renderer-specific applicability found. Registered in the game/server module; a client file is not evidence of changing an online server. Local/listen-server behavior needs checking. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-always_perform_full_spatial_partition_update"></a>
## `ConVars/always_perform_full_spatial_partition_update`

Name suggests always doing a full spatial partition update; no detailed help is provided. The active value is present in Valve’s own stock gameinfo.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L1309](../../../stable-config/gameinfo.gi#L1309)) |
| Experimental | `1` (active, [L1309](../../../experimental-config/gameinfo.gi#L1309)) |
| Stock gameinfo override | `1` (active, [L660](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L660)) |
| OptimizationLock pinned upstream | `1` (active, [L1484](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1484)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll developmentonly gamedll replicated`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retained stock behavior; correctness, work distribution, and online replicated value are not established by this audit.

**Applicability and effectiveness:** No renderer-specific applicability found. Replicated: server authority may replace a local request online; startup assignment does not prove online value. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-animgraph_enable_dirty_netvar_optimization"></a>
## `ConVars/animgraph_enable_dirty_netvar_optimization`

Name suggests avoiding redundant animation-graph network-variable work. The pinned dump registers it without descriptive help.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L1144](../../../stable-config/gameinfo.gi#L1144)) |
| Experimental | `true` (active, [L1144](../../../experimental-config/gameinfo.gi#L1144)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L1319](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1319)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly replicated`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested true matches the declared default; no incremental benefit over that default is demonstrated.

**Applicability and effectiveness:** No renderer-specific applicability found. Replicated: server authority may replace a local request online; startup assignment does not prove online value. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-animgraph_enable_parallel_op_evaluation"></a>
## `ConVars/animgraph_enable_parallel_op_evaluation`

Commented parallel-animation example absent from this dump. Current name, registration, and availability remain unknown; do not infer it works from an older Source engine.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (disabled, [L1019](../../../stable-config/gameinfo.gi#L1019)) |
| Experimental | `1` (disabled, [L1019](../../../experimental-config/gameinfo.gi#L1019)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (disabled, [L1194](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1194)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** No isolated performance or gameplay measurement is recorded for this entry. A default pin is not evidence of a benefit; behavior and cost require a controlled comparison if a change is proposed.

**Applicability and effectiveness:** Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-animgraph_enable_parallel_preupdate"></a>
## `ConVars/animgraph_enable_parallel_preupdate`

Commented parallel-animation example absent from this dump. Current name, registration, and availability remain unknown; do not infer it works from an older Source engine.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (disabled, [L1020](../../../stable-config/gameinfo.gi#L1020)) |
| Experimental | `1` (disabled, [L1020](../../../experimental-config/gameinfo.gi#L1020)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (disabled, [L1195](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1195)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** No isolated performance or gameplay measurement is recorded for this entry. A default pin is not evidence of a benefit; behavior and cost require a controlled comparison if a change is proposed.

**Applicability and effectiveness:** Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-battery_saver"></a>
## `ConVars/battery_saver`

Not present in the pinned dump; the old name/comment suggests a system-performance control, but current registration and behavior are unresolved.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (disabled, [L803](../../../stable-config/gameinfo.gi#L803)) |
| Experimental | `0` (disabled, [L803](../../../experimental-config/gameinfo.gi#L803)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (disabled, [L978](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L978)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** No evidence from this snapshot supports power, scheduling, or performance claims. Absence is not proof of removal.

**Applicability and effectiveness:** Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-cam_idealdelta"></a>
## `ConVars/cam_idealdelta`

Controls how quickly third-person camera offsets move toward ideal angles.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L693](../../../stable-config/gameinfo.gi#L693)) |
| Experimental | `0` (active, [L693](../../../experimental-config/gameinfo.gi#L693)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L868](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L868)) |

**Valve registration:** default `4`; bounds `not declared … not declared`; flags `archive clientdll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Controls the speed when matching offset to ideal angles in thirdperson view

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested 0 may affect camera convergence; whether Deadlock’s hero camera uses this inherited path is unverified.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. A saved value may supersede the file. Five archive names matched saved values on one profile (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Check launch options and persistence separately. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-cam_idealdist"></a>
## `ConVars/cam_idealdist`

Name suggests ideal third-person camera distance; no explanatory Valve help is present.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (disabled, [L951](../../../stable-config/gameinfo.gi#L951)) |
| Experimental | `0` (disabled, [L951](../../../experimental-config/gameinfo.gi#L951)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (disabled, [L1126](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1126)) |

**Valve registration:** default `150`; bounds `not declared … not declared`; flags `archive clientdll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Commented only; whether the current hero camera uses this setting is unknown.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. A saved value may supersede the file. Five archive names matched saved values on one profile (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Check launch options and persistence separately. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-cam_ideallag"></a>
## `ConVars/cam_ideallag`

Controls lag while the third-person offset follows ideal angles.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L694](../../../stable-config/gameinfo.gi#L694)) |
| Experimental | `0` (active, [L694](../../../experimental-config/gameinfo.gi#L694)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L869](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L869)) |

**Valve registration:** default `4`; bounds `not declared … not declared`; flags `archive clientdll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Amount of lag used when matching offset to ideal angles in thirdperson view

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested 0 targets lag in this specific camera path; it does not prove reduced input latency in Deadlock.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. A saved value may supersede the file. Five archive names matched saved values on one profile (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Check launch options and persistence separately. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Owner Hideout probe on 2026-11-03, build 6842. Live value matched saved 4 over the file request. Current precedence untested.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-cc_captiontrace"></a>
## `ConVars/cc_captiontrace`

Reports missing captions: 0 none, 1 console, 2 HUD.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L869](../../../stable-config/gameinfo.gi#L869)) |
| Experimental | `0` (active, [L869](../../../experimental-config/gameinfo.gi#L869)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1044](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1044)) |

**Valve registration:** default `1`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Show missing closecaptions (0 = no, 1 = devconsole, 2 = show in hud)

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested 0 suppresses this diagnostic output if honored. It does not turn off all captions and is not a measured CPU saving.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-cl_aggregate_particles"></a>
## `ConVars/cl_aggregate_particles`

Selects particle aggregation. The dump registers the switch without explaining its grouping algorithm; stock gameinfo already requests it.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L811](../../../stable-config/gameinfo.gi#L811)); `true` (active, [L1297](../../../stable-config/gameinfo.gi#L1297)) |
| Experimental | `true` (active, [L811](../../../experimental-config/gameinfo.gi#L811)); `true` (active, [L1297](../../../experimental-config/gameinfo.gi#L1297)) |
| Stock gameinfo override | `true` (active, [L648](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L648)) |
| OptimizationLock pinned upstream | `true` (active, [L986](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L986)); `true` (active, [L1472](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1472)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. Valve stock gameinfo also assigns this key; distinguish that startup override from the engine-declared default.

**Benefits and trade-offs:** Changing particle quality or scheduling can affect ability readability and effect timing as well as CPU/GPU work. No general FPS or latency benefit was measured.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Multiple active occurrences are preserved; no engine winner is assumed. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-cl_async_usercmd_send"></a>
## `ConVars/cl_async_usercmd_send`

Asynchronous user-command send switch inferred from its name; the pinned dump supplies no help.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (disabled, [L794](../../../stable-config/gameinfo.gi#L794)); `false` (active, [L1191](../../../stable-config/gameinfo.gi#L1191)) |
| Experimental | `true` (disabled, [L794](../../../experimental-config/gameinfo.gi#L794)); `false` (active, [L1191](../../../experimental-config/gameinfo.gi#L1191)) |
| Stock gameinfo override | `false` (active, [L542](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L542)) |
| OptimizationLock pinned upstream | `true` (disabled, [L969](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L969)); `false` (active, [L1366](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1366)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Valve stock explicitly sets false and comments that early prediction required by async sending is not supported. The true example is intentionally commented.

**Benefits and trade-offs:** Do not enable the commented example on the assumption it smooths network jitter; that conflicts with Valve’s own stock rationale.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Only the active occurrences request a value. The disabled examples do not cancel them. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-cl_async_usercmd_send_disabled_recvmargin_min"></a>
## `ConVars/cl_async_usercmd_send_disabled_recvmargin_min`

Absent from the dump but present in Valve stock. The stock comment describes extra receive margin when async sending is disabled.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0.5` (active, [L1188](../../../stable-config/gameinfo.gi#L1188)) |
| Experimental | `0.5` (active, [L1188](../../../experimental-config/gameinfo.gi#L1188)) |
| Stock gameinfo override | `0.5` (active, [L539](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L539)) |
| OptimizationLock pinned upstream | `0.5` (active, [L1363](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1363)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Absence does not prove removal. Exact runtime units and applicability of 0.5 remain unverified despite the stock provenance.

**Applicability and effectiveness:** Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-cl_batch_entity_list_ops_during_latch"></a>
## `ConVars/cl_batch_entity_list_ops_during_latch`

Batches entity-list insertions/removals during interpolation latching; Valve identifies avoiding mutex contention as the intent.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L873](../../../stable-config/gameinfo.gi#L873)) |
| Experimental | `true` (active, [L873](../../../experimental-config/gameinfo.gi#L873)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L1048](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1048)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Batch entity list adds / removes while latching interpolated variables to avoid mutex contention.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** The intended contention reduction is documented; a frame-time gain, memory cost, or correctness change on this build is not measured.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-cl_bone_cache_optimization"></a>
## `ConVars/cl_bone_cache_optimization`

Name suggests enabling a client bone-cache optimization; Valve provides no further help.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L1060](../../../stable-config/gameinfo.gi#L1060)) |
| Experimental | `1` (active, [L1060](../../../experimental-config/gameinfo.gi#L1060)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L1235](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1235)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested 1 matches the declared true default. No incremental benefit is demonstrated.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-cl_clock_buffer_ticks"></a>
## `ConVars/cl_clock_buffer_ticks`

Adds ticks of clock-synchronization receive margin to smooth packet loss. Valve help calls this a replacement for cl_interp_ratio/cl_interp.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L1189](../../../stable-config/gameinfo.gi#L1189)) |
| Experimental | `1` (active, [L1189](../../../experimental-config/gameinfo.gi#L1189)) |
| Stock gameinfo override | `1` (active, [L540](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L540)) |
| OptimizationLock pinned upstream | `1` (active, [L1364](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1364)) |

**Valve registration:** default `0`; bounds `not declared … not declared`; flags `developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Clock sync will try to maintain an additional margin of N ticks.  This is intended to smooth over packet loss, and is a replacement for cl_interp_ratio / cl_interp.  This value is simply added to cl_clock_recvmargin_desired

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains stock 1. It is not a zero-latency setting; actual prediction offset requires runtime capture and cannot be calculated from another Source game’s tick rate.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-cl_disable_ragdolls"></a>
## `ConVars/cl_disable_ragdolls`

Ragdoll-disable toggle with no descriptive Valve help; requested 0 retains its false default.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L766](../../../stable-config/gameinfo.gi#L766)) |
| Experimental | `0` (active, [L766](../../../experimental-config/gameinfo.gi#L766)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L941](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L941)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `cheat clientdll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Upstream explicitly keeps this off because it reports problems with Doorman’s ultimate when enabled. This is upstream experience, not a test from this audit.

**Benefits and trade-offs:** Do not infer that the other ragdoll reductions are safe just because this switch remains false.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two cheat-flagged lines read this file's values in a local session (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)); online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-cl_enable_eye_occlusion"></a>
## `ConVars/cl_enable_eye_occlusion`

Absent from the dump; the name suggests an eye occlusion feature, but current registration/use is unresolved.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L874](../../../stable-config/gameinfo.gi#L874)) |
| Experimental | `false` (active, [L874](../../../experimental-config/gameinfo.gi#L874)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1049](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1049)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** No basis to claim current model/shading or CPU changes.

**Applicability and effectiveness:** Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-cl_fasttempentcollision"></a>
## `ConVars/cl_fasttempentcollision`

Registered temporary-entity collision-related setting; the dump gives no help defining the numeric value.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1000` (active, [L770](../../../stable-config/gameinfo.gi#L770)) |
| Experimental | `1000` (active, [L770](../../../experimental-config/gameinfo.gi#L770)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1000` (active, [L945](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L945)) |

**Valve registration:** default `5`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** The requested 1000 versus default 5 cannot safely be described as a collision cap, budget, or faster path from the name alone.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-cl_generate_postdataupdatepreserved"></a>
## `ConVars/cl_generate_postdataupdatepreserved`

Valve help: whether PostDataUpdatePreserved callbacks run for entities that had no changes but are still in the PVS. Default true, requested false.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L875](../../../stable-config/gameinfo.gi#L875)) |
| Experimental | `false` (active, [L875](../../../experimental-config/gameinfo.gi#L875)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1050](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1050)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Do we invoke PostDataUpdatePreserved callbacks for entities that had no changes but are still in the PVS?

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Added by OptimizationLock 3.8; both configs take it with the 3.8 sync at the owner's request (stable first, experimental the same day).

**Benefits and trade-offs:** Skipping callbacks for unchanged entities may save client CPU; if any client logic relies on those callbacks, state could update late. Both the saving and any side effect are unverified.

**Applicability and effectiveness:** No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump and upstream review only (2026-11-02 sync). No in-game test or measured FPS/latency result.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/69a665c27524040072e66f7b7b4afdc57c6b320e/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/Sqooky/OptimizationLock/commit/01992b4ddd1b0dd2ff493770da2246f1e46dac05).

<a id="setting-convars-cl_input_enable_raw_keyboard"></a>
## `ConVars/cl_input_enable_raw_keyboard`

Enables raw keyboard input.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (disabled, [L961](../../../stable-config/gameinfo.gi#L961)) |
| Experimental | `1` (disabled, [L961](../../../experimental-config/gameinfo.gi#L961)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (disabled, [L1136](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1136)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `release`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Enable raw keyboard input

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Commented example retained from upstream; upstream reports issues when holding keys after Alt upgrades.

**Benefits and trade-offs:** No active assignment. Raw input is not evidence of lower latency or compatibility on this build; the reported issue was not reproduced.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-cl_interp"></a>
## `ConVars/cl_interp`

A command to report effective interpolation time. The client also contains a diagnostic that cl_interp cannot be changed. The disabled 0.01 is not evidence of a writable delay.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0.01` (disabled, [L796](../../../stable-config/gameinfo.gi#L796)) |
| Experimental | `0.01` (disabled, [L796](../../../experimental-config/gameinfo.gi#L796)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0.01` (disabled, [L971](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L971)) |

**[Console command](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/commands.txt)** `clientdll release`. Read the effective client simulation interpolation amount in terms of time.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Disabled example only. No argument handling or performance benefit established.

**Applicability and effectiveness:** The command registration supplies no variable default or range. Execution through this section is unverified. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for command registration. Execution through a value assignment remains unverified. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/commands.txt#L1361); [evidence 4](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/bin/win64/client_strings.txt#L21528).

<a id="setting-convars-cl_interp_parallel"></a>
## `ConVars/cl_interp_parallel`

Runs interpolation concurrently for entities without children.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L876](../../../stable-config/gameinfo.gi#L876)); `1` (active, [L1310](../../../stable-config/gameinfo.gi#L1310)) |
| Experimental | `true` (active, [L876](../../../experimental-config/gameinfo.gi#L876)); `1` (active, [L1310](../../../experimental-config/gameinfo.gi#L1310)) |
| Stock gameinfo override | `1` (active, [L661](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L661)) |
| OptimizationLock pinned upstream | `true` (active, [L1051](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1051)); `1` (active, [L1485](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1485)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Run interpolation in parallel for entities with no children.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Pinned Valve stock sets 1; the earlier upstream true assignment expresses the same boolean intent. The duplicate is redundant text, not two additive optimizations.

**Benefits and trade-offs:** Parallel execution can redistribute work; the current file does not establish how much eligible interpolation work a match has.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Multiple active occurrences are preserved; no engine winner is assumed. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-cl_interp_ratio"></a>
## `ConVars/cl_interp_ratio`

Valve’s legacy-style help describes interpolation as this ratio divided by cl_updaterate; its clock-buffer help also says that mechanism replaces ratio/interp.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (disabled, [L797](../../../stable-config/gameinfo.gi#L797)); `0` (active, [L1190](../../../stable-config/gameinfo.gi#L1190)) |
| Experimental | `1` (disabled, [L797](../../../experimental-config/gameinfo.gi#L797)); `0` (active, [L1190](../../../experimental-config/gameinfo.gi#L1190)) |
| Stock gameinfo override | `0` (active, [L541](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L541)) |
| OptimizationLock pinned upstream | `1` (disabled, [L972](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L972)); `0` (active, [L1365](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1365)) |

**Valve registration:** default `2`; bounds `not declared … not declared`; flags `clientdll userinfo`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Sets the client simulation interpolation amount, in terms of server updates (final amount is cl_interp_ratio / cl_updaterate).

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains Valve stock 0; the separate ratio 1 example is commented.

**Benefits and trade-offs:** These competing descriptions do not establish the active implementation. Zero must not be advertised as zero interpolation/latency; runtime packet/interpolation capture is needed.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Only the active occurrences request a value. The disabled examples do not cancel them. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-cl_max_particle_pvs_aabb_edge_length"></a>
## `ConVars/cl_max_particle_pvs_aabb_edge_length`

Appears to bound particle visibility volumes; the dump does not describe the algorithm or units. Stock gameinfo already supplies a value.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `100` (active, [L1294](../../../stable-config/gameinfo.gi#L1294)) |
| Experimental | `100` (active, [L1294](../../../experimental-config/gameinfo.gi#L1294)) |
| Stock gameinfo override | `100` (active, [L645](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L645)) |
| OptimizationLock pinned upstream | `100` (active, [L1469](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1469)) |

**Valve registration:** default `0`; bounds `not declared … not declared`; flags `release`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. Valve stock gameinfo also assigns this key; distinguish that startup override from the engine-declared default.

**Benefits and trade-offs:** Changing particle quality or scheduling can affect ability readability and effect timing as well as CPU/GPU work. No general FPS or latency benefit was measured.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-cl_particle_batch_mode"></a>
## `ConVars/cl_particle_batch_mode`

Selects a particle batch mode. The current dump supplies no enum documentation; upstream comments are not a verified range.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L812](../../../stable-config/gameinfo.gi#L812)) |
| Experimental | `1` (active, [L812](../../../experimental-config/gameinfo.gi#L812)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L987](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L987)) |

**Valve registration:** default `1`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Changing particle quality or scheduling can affect ability readability and effect timing as well as CPU/GPU work. No general FPS or latency benefit was measured.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-cl_particle_fallback_base"></a>
## `ConVars/cl_particle_fallback_base`

Sets the base contribution to choosing cheaper particle effects under load.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `5` (active, [L813](../../../stable-config/gameinfo.gi#L813)) |
| Experimental | `5` (active, [L813](../../../experimental-config/gameinfo.gi#L813)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `5` (active, [L988](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L988)) |

**Valve registration:** default `0`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Base for falling back to cheaper effects under load.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Changing particle quality or scheduling can affect ability readability and effect timing as well as CPU/GPU work. No general FPS or latency benefit was measured.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-cl_particle_fallback_multiplier"></a>
## `ConVars/cl_particle_fallback_multiplier`

Scales the choice of cheaper particle fallback effects under load.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `10` (active, [L814](../../../stable-config/gameinfo.gi#L814)) |
| Experimental | `10` (active, [L814](../../../experimental-config/gameinfo.gi#L814)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `10` (active, [L989](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L989)) |

**Valve registration:** default `0`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Multiplier for falling back to cheaper effects under load.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Changing particle quality or scheduling can affect ability readability and effect timing as well as CPU/GPU work. No general FPS or latency benefit was measured.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-cl_particle_max_count"></a>
## `ConVars/cl_particle_max_count`

Appears to cap particle count; exact scope and the meaning of zero are not described in the current dump.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1500` (disabled, [L962](../../../stable-config/gameinfo.gi#L962)) |
| Experimental | `1500` (disabled, [L962](../../../experimental-config/gameinfo.gi#L962)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1500` (disabled, [L1137](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1137)) |

**Valve registration:** default `0`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Changing particle quality or scheduling can affect ability readability and effect timing as well as CPU/GPU work. No general FPS or latency benefit was measured.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-cl_particle_sim_fallback_base_multiplier"></a>
## `ConVars/cl_particle_sim_fallback_base_multiplier`

Controls how aggressively newly created particle systems fall back after their simulation exceeds the configured time threshold.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `100` (active, [L815](../../../stable-config/gameinfo.gi#L815)) |
| Experimental | `100` (active, [L815](../../../experimental-config/gameinfo.gi#L815)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `100` (active, [L990](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L990)) |

**Valve registration:** default `5`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** How aggressive the switch to fallbacks will be depending on how far over the cl_particle_sim_fallback_threshold_ms the sim time is.  Higher numbers are more aggressive.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Changing particle quality or scheduling can affect ability readability and effect timing as well as CPU/GPU work. No general FPS or latency benefit was measured.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-cl_particle_sim_fallback_threshold_ms"></a>
## `ConVars/cl_particle_sim_fallback_threshold_ms`

Sets the particle simulation time threshold before newly created systems begin using cheaper fallback versions; the name identifies milliseconds.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L816](../../../stable-config/gameinfo.gi#L816)); `0.3` (disabled, [L963](../../../stable-config/gameinfo.gi#L963)) |
| Experimental | `1` (active, [L816](../../../experimental-config/gameinfo.gi#L816)); `0.3` (disabled, [L963](../../../experimental-config/gameinfo.gi#L963)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L991](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L991)); `0.3` (disabled, [L1138](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1138)) |

**Valve registration:** default `6`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Amount of simulation time that can elapse before new systems start falling back to cheaper versions

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Changing particle quality or scheduling can affect ability readability and effect timing as well as CPU/GPU work. No general FPS or latency benefit was measured.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Only the active occurrences request a value. The disabled examples do not cancel them. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-cl_phys_animated_hierarchy"></a>
## `ConVars/cl_phys_animated_hierarchy`

Name suggests animated physics hierarchy handling; the dump has no descriptive help. Exact scheduling and interaction with current Deadlock physics are unresolved.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L1061](../../../stable-config/gameinfo.gi#L1061)) |
| Experimental | `false` (active, [L1061](../../../experimental-config/gameinfo.gi#L1061)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1236](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1236)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** A name containing threaded or batch is not evidence of a speedup. Test stability and workload only if proposing to change its preserved value.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-cl_phys_assume_fixed_tick_interval"></a>
## `ConVars/cl_phys_assume_fixed_tick_interval`

Chooses fixed client tick interval assumptions for physics substeps; false recalculates substeps from elapsed time each client tick.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L877](../../../stable-config/gameinfo.gi#L877)) |
| Experimental | `true` (active, [L877](../../../experimental-config/gameinfo.gi#L877)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L1052](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1052)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** If true, we assume the client uses a fixed tickrate like the server (which may not always be true). If false, we recalculate the number of physics substeps in each client tick based on the actual elapsed time in the tick.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested true matches the declared default. No extra gain from the pin is established.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-cl_phys_enabled"></a>
## `ConVars/cl_phys_enabled`

Master enable for client physics simulation, per Valve help.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L612](../../../stable-config/gameinfo.gi#L612)); `false` (disabled, [L964](../../../stable-config/gameinfo.gi#L964)) |
| Experimental | `true` (active, [L612](../../../experimental-config/gameinfo.gi#L612)); `false` (disabled, [L964](../../../experimental-config/gameinfo.gi#L964)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L799](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L799)); `false` (disabled, [L1139](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1139)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat clientdll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Enable all physics simulation

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Active true retains the default; a false example remains commented. Upstream warns that disabling it prevents boxes from falling and freezes ragdolls.

**Benefits and trade-offs:** Do not confuse the false commented example with the active value or claim physics is currently disabled.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two cheat-flagged lines read this file's values in a local session (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)); online values are untested. Only the active occurrences request a value. The disabled examples do not cancel them. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-cl_phys_networked_start_sleep"></a>
## `ConVars/cl_phys_networked_start_sleep`

Name suggests starting networked physics bodies asleep; the dump has no descriptive help. Exact scheduling and interaction with current Deadlock physics are unresolved.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L1062](../../../stable-config/gameinfo.gi#L1062)) |
| Experimental | `true` (active, [L1062](../../../experimental-config/gameinfo.gi#L1062)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L1237](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1237)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** A name containing threaded or batch is not evidence of a speedup. Test stability and workload only if proposing to change its preserved value.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-cl_phys_sleep_enable"></a>
## `ConVars/cl_phys_sleep_enable`

Allows dynamic physics bodies to sleep when eligible.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L1063](../../../stable-config/gameinfo.gi#L1063)) |
| Experimental | `true` (active, [L1063](../../../experimental-config/gameinfo.gi#L1063)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L1238](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1238)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat clientdll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Enable sleeping for dynamic physics bodies.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested true matches the declared default. Benefit depends on physics bodies and their activity; there is no measured incremental saving.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two cheat-flagged lines read this file's values in a local session (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)); online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-cl_poll_network_early"></a>
## `ConVars/cl_poll_network_early`

When true, polls network messages every frame rather than every tick.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1182](../../../stable-config/gameinfo.gi#L1182)) |
| Experimental | `0` (active, [L1182](../../../experimental-config/gameinfo.gi#L1182)) |
| Stock gameinfo override | `0` (active, [L533](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L533)) |
| OptimizationLock pinned upstream | `0` (active, [L1357](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1357)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `release`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Enable polling for network messages every frame, instead of every tick

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains stock false despite declared default true. Actual input/network latency impact is not measured; changing to true would be a tuning change.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-cl_ragdoll_default_scale"></a>
## `ConVars/cl_ragdoll_default_scale`

Name suggests the default ragdoll scale, but the dump does not define units, application stage, or zero behavior.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1064](../../../stable-config/gameinfo.gi#L1064)) |
| Experimental | `0` (active, [L1064](../../../experimental-config/gameinfo.gi#L1064)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1239](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1239)) |

**Valve registration:** default `1`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested 0 is an inherited visual reduction. It is not evidence that no ragdoll physics is simulated.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-cl_ragdoll_limit"></a>
## `ConVars/cl_ragdoll_limit`

Caps the number of displayed ragdolls; Valve documents -1 as unlimited.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L767](../../../stable-config/gameinfo.gi#L767)) |
| Experimental | `0` (active, [L767](../../../experimental-config/gameinfo.gi#L767)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L942](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L942)) |

**Valve registration:** default `20`; bounds `not declared … not declared`; flags `archive clientdll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Maximum number of ragdolls to show (-1 disables limit)

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited requested 0 retained with the accepted baseline. The stable inline default -1 is stale: the pinned declared default is 20.

**Benefits and trade-offs:** Zero requests a zero-ragdoll limit; timing/retirement details and gameplay readability still need testing. This differs from disabling the underlying physics system.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. A saved value may supersede the file. Five archive names matched saved values on one profile (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Check launch options and persistence separately. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Owner Hideout probe on 2026-11-03, build 6842. Live value matched saved 20 over the file request. Current precedence untested.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-cl_resend"></a>
## `ConVars/cl_resend`

Delay in seconds before resending a connection attempt.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `15` (disabled, [L799](../../../stable-config/gameinfo.gi#L799)) |
| Experimental | `15` (disabled, [L799](../../../experimental-config/gameinfo.gi#L799)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `15` (disabled, [L974](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L974)) |

**Valve registration:** default `0.5`; bounds `0.1 … 2`; flags `release`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Delay in seconds before the client will resend the 'connect' attempt

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Outside declared bounds** 15. Rejection or clamping unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** The disabled 15-second example exceeds the declared maximum of 2. Retry timing during connection does not demonstrate protection from later disconnects.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-cl_retire_low_priority_lights"></a>
## `ConVars/cl_retire_low_priority_lights`

Allows higher-priority dynamic lights to replace lower-priority ones.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L750](../../../stable-config/gameinfo.gi#L750)) |
| Experimental | `1` (active, [L750](../../../experimental-config/gameinfo.gi#L750)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L925](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L925)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Low priority dlights are replaced by high priority ones

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested true can change which light contributions survive if the path is active; neither a guaranteed reduction in all lights nor a measured performance gain follows.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-cl_show_splashes"></a>
## `ConVars/cl_show_splashes`

Name/upstream comments identify drawing splash effects; no detailed Valve help.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L778](../../../stable-config/gameinfo.gi#L778)) |
| Experimental | `0` (active, [L778](../../../experimental-config/gameinfo.gi#L778)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L953](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L953)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested 0 may reduce visible effects and readability if honored; CPU/GPU savings are unmeasured.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-cl_simulate_dormant_entities"></a>
## `ConVars/cl_simulate_dormant_entities`

Name suggests simulating dormant client entities; exact dormancy conditions and behavior are not documented in the dump.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L912](../../../stable-config/gameinfo.gi#L912)) |
| Experimental | `false` (active, [L912](../../../experimental-config/gameinfo.gi#L912)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1087](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1087)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested false could suppress updates if used. Visibility transitions and animation correctness require testing; CPU savings are unverified.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-cl_skip_update_animations"></a>
## `ConVars/cl_skip_update_animations`

Skips game animations when enabled, according to Valve help.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (disabled, [L965](../../../stable-config/gameinfo.gi#L965)) |
| Experimental | `true` (disabled, [L965](../../../experimental-config/gameinfo.gi#L965)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (disabled, [L1140](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1140)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Enable to skip game animations

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Commented only. The upstream report of menu models freezing in an A-pose is unverified here; do not treat skipped animation as a free optimization.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-cl_smoothtime"></a>
## `ConVars/cl_smoothtime`

Time in seconds for smoothing the client view after a prediction error.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0.01` (disabled, [L798](../../../stable-config/gameinfo.gi#L798)) |
| Experimental | `0.01` (disabled, [L798](../../../experimental-config/gameinfo.gi#L798)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0.01` (disabled, [L973](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L973)) |

**Valve registration:** default `0.2`; bounds `0.01 … 2`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Smooth client's view after prediction error over this many seconds

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Commented 0.01 would shorten correction smoothing if honored; it does not reduce packet transit or input processing time.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-cl_tickpacket_desired_queuelength"></a>
## `ConVars/cl_tickpacket_desired_queuelength`

Multiplied by the tick interval and added to cl_tickpacket_recvmargin_desired to produce the desired receive margin.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L1187](../../../stable-config/gameinfo.gi#L1187)) |
| Experimental | `1` (active, [L1187](../../../experimental-config/gameinfo.gi#L1187)) |
| Stock gameinfo override | `1` (active, [L538](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L538)) |
| OptimizationLock pinned upstream | `1` (active, [L1362](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1362)) |

**Valve registration:** default `0`; bounds `0 … 5`; flags `userinfo`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** This value, multiplied by the tick interval, is added to cl_tickpacket_recvmargin_desired to obtain the effective desired recv margin.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains stock 1. The dump limits the field to 0–5; do not assume a fixed tick rate or exact end-to-end latency from this value.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-cl_tickpacket_recvmargin_desired"></a>
## `ConVars/cl_tickpacket_recvmargin_desired`

Target user-command arrival margin in milliseconds before the server needs the command.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `5` (active, [L1186](../../../stable-config/gameinfo.gi#L1186)) |
| Experimental | `5` (active, [L1186](../../../experimental-config/gameinfo.gi#L1186)) |
| Stock gameinfo override | `5` (active, [L537](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L537)) |
| OptimizationLock pinned upstream | `5` (active, [L1361](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1361)) |

**Valve registration:** default `5`; bounds `not declared … not declared`; flags `developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Recvmargin-based usercommand pacing will try to maintain N ms margin between user command arriving at the server and the server needing that user command.  See also cl_tickpacket_desired_queuelength.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains stock 5. This margin is not complete network latency; packet pacing, other margins and server conditions also matter.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-cl_updaterate"></a>
## `ConVars/cl_updaterate`

Number of update packets per second requested from the server; a request is not proof the server sends that many.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `128` (disabled, [L795](../../../stable-config/gameinfo.gi#L795)); `128` (active, [L1315](../../../stable-config/gameinfo.gi#L1315)) |
| Experimental | `128` (disabled, [L795](../../../experimental-config/gameinfo.gi#L795)); `128` (active, [L1315](../../../experimental-config/gameinfo.gi#L1315)) |
| Stock gameinfo override | `128` (active, [L665](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L665)) |
| OptimizationLock pinned upstream | `128` (disabled, [L970](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L970)); `128` (active, [L1490](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1490)) |

**Valve registration:** default `20`; bounds `not declared … not declared`; flags `archive clientdll userinfo`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Number of packets per second of updates you are requesting from the server

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains Valve stock 128 although the declared default is 20; the commented 128 example duplicates the intent.

**Benefits and trade-offs:** Do not infer a 128 Hz simulation tick rate or actual snapshot delivery from this value alone.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. A saved value may supersede the file. Five archive names matched saved values on one profile (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Check launch options and persistence separately. Only the active occurrences request a value. The disabled examples do not cancel them. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-cl_usesocketsforloopback"></a>
## `ConVars/cl_usesocketsforloopback`

For local listen-server connections, uses the network stack and 127.0.0.1 instead of the engine loopback route, enabling fake lag/loss testing.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L1181](../../../stable-config/gameinfo.gi#L1181)) |
| Experimental | `1` (active, [L1181](../../../experimental-config/gameinfo.gi#L1181)) |
| Stock gameinfo override | `1` (active, [L532](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L532)) |
| OptimizationLock pinned upstream | `1` (active, [L1356](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1356)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** When connecting to local listen server (for example, using the 'map' command), default to loopback=false, which connects to '127.0.0.1' instead of 'loopback'.  This uses the network stack so that fake lag/loss can be simulated.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains stock 1. It is a local connection/testing choice, not a faster internet-server transport.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-closecaption"></a>
## `ConVars/closecaption`

Enables closed captions; requested false matches the declared default.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L726](../../../stable-config/gameinfo.gi#L726)) |
| Experimental | `false` (active, [L726](../../../experimental-config/gameinfo.gi#L726)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L901](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L901)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `archive clientdll per_user userinfo`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Enable close captioning.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**UI binding** [popup_settings.xml L1382](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/pak01_dir/panorama/layout/popups/popup_settings.xml#L1382). Check saved and live values after changing this control.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Captions may convey audio information. No performance improvement is established by disabling them.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. A saved value may supersede the file. Five archive names matched saved values on one profile (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Check launch options and persistence separately. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-cloth_filter_transform_stateless"></a>
## `ConVars/cloth_filter_transform_stateless`

Selects the stateless FilterTransform variant for cloth; the stock value 0 keeps it disabled.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1287](../../../stable-config/gameinfo.gi#L1287)) |
| Experimental | `0` (active, [L1287](../../../experimental-config/gameinfo.gi#L1287)) |
| Stock gameinfo override | `0` (active, [L638](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L638)) |
| OptimizationLock pinned upstream | `0` (active, [L1462](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1462)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Enable the new, stateless version of FilterTransform

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Implementation and performance difference are not described. The repository retains stock rather than establishing an improvement.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-cloth_sim_on_tick"></a>
## `ConVars/cloth_sim_on_tick`

Name suggests choosing tick-based cloth updates; Valve’s dump does not describe what false selects.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L771](../../../stable-config/gameinfo.gi#L771)) |
| Experimental | `0` (active, [L771](../../../experimental-config/gameinfo.gi#L771)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L946](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L946)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** The stable inline note does not explain the requested 0. It cannot be presented as disabling cloth or as a measured CPU saving; visual cadence and frame-time effects need a controlled test.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-cpu_level"></a>
## `ConVars/cpu_level`

Valve console help: CPU Level - Default: High

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (disabled, [L804](../../../stable-config/gameinfo.gi#L804)) |
| Experimental | `1` (disabled, [L804](../../../experimental-config/gameinfo.gi#L804)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (disabled, [L979](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L979)) |

**Valve registration:** default `2`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** CPU Level - Default: High

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Commented example only. These level labels do not document a per-mode implementation or an automatic performance improvement. gpu_level’s inline claim that the engine always sets 2 conflicts with the dump’s default 3 and is unverified.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-cq_buffer_bloat_msecs_max"></a>
## `ConVars/cq_buffer_bloat_msecs_max`

Maximum milliseconds of user commands the server allows a client to buffer.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `120` (active, [L1183](../../../stable-config/gameinfo.gi#L1183)) |
| Experimental | `120` (active, [L1183](../../../experimental-config/gameinfo.gi#L1183)) |
| Stock gameinfo override | `120` (active, [L534](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L534)) |
| OptimizationLock pinned upstream | `120` (active, [L1358](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1358)) |

**Valve registration:** default `150`; bounds `not declared … not declared`; flags `release replicated`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Server will not allow the client to buffer up more than N ms of commands.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains stock 120. The stable inline 64 Hz conversion is an arithmetic example, not evidence that current matches run at that tick rate; the field is replicated.

**Applicability and effectiveness:** No renderer-specific applicability found. Replicated: server authority may replace a local request online; startup assignment does not prove online value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-debug_draw_enable"></a>
## `ConVars/debug_draw_enable`

Global debug-draw-related switch, but Valve provides no further help; exact consumers are unknown.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L882](../../../stable-config/gameinfo.gi#L882)) |
| Experimental | `true` (active, [L882](../../../experimental-config/gameinfo.gi#L882)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L1057](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1057)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `developmentonly replicated`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited false from OptimizationLock; 3.8 sets true, the registered default, with a default tag. Both configs take true with the 3.8 sync. No original rationale for either value is recorded.

**Benefits and trade-offs:** Requesting the default makes this line effectively a no-op. Disabling a debug path may have no cost impact when no debug overlays are requested. Replication further prevents assuming the local value controls online rendering.

**Applicability and effectiveness:** No renderer-specific applicability found. Replicated: server authority may replace a local request online; startup assignment does not prove online value. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump and upstream review only (2026-11-02 sync). No in-game test or measured FPS/latency result.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/69a665c27524040072e66f7b7b4afdc57c6b320e/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/Sqooky/OptimizationLock/commit/01992b4ddd1b0dd2ff493770da2246f1e46dac05).

<a id="setting-convars-dsd_slow_cpu"></a>
## `ConVars/dsd_slow_cpu`

Not present in the pinned dump; the old name/comment suggests a system-performance control, but current registration and behavior are unresolved.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L1147](../../../stable-config/gameinfo.gi#L1147)) |
| Experimental | `1` (active, [L1147](../../../experimental-config/gameinfo.gi#L1147)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L1322](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1322)) |

**Valve registration:** No matching record in the pinned dump; absence does not prove removal.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** No evidence from this snapshot supports power, scheduling, or performance claims. Absence is not proof of removal.

**Applicability and effectiveness:** Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-enable_boneflex"></a>
## `ConVars/enable_boneflex`

The name and upstream label indicate bone-driven flex/deformation control; Valve provides no detailed help.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L772](../../../stable-config/gameinfo.gi#L772)) |
| Experimental | `0` (active, [L772](../../../experimental-config/gameinfo.gi#L772)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L947](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L947)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `archive clientdll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested 0 may change model deformation if honored. Which heroes/features use it and whether it saves work remain unverified.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. A saved value may supersede the file. Five archive names matched saved values on one profile (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Check launch options and persistence separately. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-enable_priority_boost"></a>
## `ConVars/enable_priority_boost`

Command with ambiguous intent. Both enable_priority_boost and disable_priority_boost have help describing disabling focus-based priority boost.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (disabled, [L805](../../../stable-config/gameinfo.gi#L805)) |
| Experimental | `true` (disabled, [L805](../../../experimental-config/gameinfo.gi#L805)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (disabled, [L980](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L980)) |

**[Console command](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/commands.txt)** `defensive developmentonly`. Disable focus based priority boost

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Disabled example only. No argument handling or performance benefit established.

**Applicability and effectiveness:** The command registration supplies no variable default or range. Execution through this section is unverified. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for command registration. Execution through a value assignment remains unverified. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/commands.txt#L1872); [evidence 4](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/commands.txt#L1790).

<a id="setting-convars-engine_accurate_input_processing_delta_time"></a>
## `ConVars/engine_accurate_input_processing_delta_time`

Uses time since the preceding input-processing pass when processing input several times within a frame.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L689](../../../stable-config/gameinfo.gi#L689)) |
| Experimental | `true` (active, [L689](../../../experimental-config/gameinfo.gi#L689)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L864](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L864)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** When true, elapsed time given to the input processing will be the time elapsed since the last input processing. This is only relevant when input is processed multiple times per frame ( i.e. multiple ticks per frame)

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Relevant when multiple simulation ticks occur per frame. This does not establish lower end-to-end input latency, and any feel change needs measurement.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-engine_low_latency_sleep_after_client_tick"></a>
## `ConVars/engine_low_latency_sleep_after_client_tick`

When low-latency mode is active, selects whether its sleep occurs after client simulation on tick frames.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L678](../../../stable-config/gameinfo.gi#L678)) |
| Experimental | `false` (active, [L678](../../../experimental-config/gameinfo.gi#L678)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L853](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L853)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `release`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** When r_low_latency is enabled, this moves the low latency sleep on tick frames to happen after client simulation.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Requested false retains the declared default.

**Benefits and trade-offs:** Conditional on the low-latency path. It is not a blanket toggle for Reflex or a measured latency improvement.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/60).

<a id="setting-convars-engine_max_ticks_to_simulate"></a>
## `ConVars/engine_max_ticks_to_simulate`

Limits simulation ticks processed per frame. Valve explicitly states that exceeding the cap makes simulation fall behind real time.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `2` (active, [L884](../../../stable-config/gameinfo.gi#L884)) |
| Experimental | `2` (active, [L884](../../../experimental-config/gameinfo.gi#L884)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `2` (active, [L1059](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1059)) |

**Valve registration:** default `-1`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Max number of ticks to simulate per frame, after which simulation will start to slow down compared to real time.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested 2 may bound a frame’s simulation work at the cost of catch-up capacity. Whether it reduces fight stalls or worsens recovery must be measured; it is not a generic faster-simulation setting.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-ent_joint_lines"></a>
## `ConVars/ent_joint_lines`

Valve console help: Draw a line between a rendered joint and its parent.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (disabled, [L1016](../../../stable-config/gameinfo.gi#L1016)) |
| Experimental | `false` (disabled, [L1016](../../../experimental-config/gameinfo.gi#L1016)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (disabled, [L1191](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1191)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat gamedll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Draw a line between a rendered joint and its parent.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Commented server-side debug drawing examples, not gameplay quality settings. There is no performance benefit to disabling an overlay that is not in use.

**Applicability and effectiveness:** No renderer-specific applicability found. Registered in the game/server module; a client file is not evidence of changing an online server. Local/listen-server behavior needs checking. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two cheat-flagged lines read this file's values in a local session (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)); online values are untested. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-ent_joint_names"></a>
## `ConVars/ent_joint_names`

Valve console help: Draw the name of a rendered joint.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (disabled, [L1017](../../../stable-config/gameinfo.gi#L1017)) |
| Experimental | `false` (disabled, [L1017](../../../experimental-config/gameinfo.gi#L1017)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (disabled, [L1192](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1192)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat gamedll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Draw the name of a rendered joint.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Commented server-side debug drawing examples, not gameplay quality settings. There is no performance benefit to disabling an overlay that is not in use.

**Applicability and effectiveness:** No renderer-specific applicability found. Registered in the game/server module; a client file is not evidence of changing an online server. Local/listen-server behavior needs checking. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two cheat-flagged lines read this file's values in a local session (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)); online values are untested. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-fx_drawmetalspark"></a>
## `ConVars/fx_drawmetalspark`

Draws metal-spark effects.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L1149](../../../stable-config/gameinfo.gi#L1149)) |
| Experimental | `false` (active, [L1149](../../../experimental-config/gameinfo.gi#L1149)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1324](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1324)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Draw metal spark effects.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested false removes that presentation if honored; any performance benefit depends on the effect being used and has not been measured.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-gpu_level"></a>
## `ConVars/gpu_level`

Valve console help: GPU Level - Default: High

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (disabled, [L966](../../../stable-config/gameinfo.gi#L966)) |
| Experimental | `1` (disabled, [L966](../../../experimental-config/gameinfo.gi#L966)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (disabled, [L1141](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1141)) |

**Valve registration:** default `3`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** GPU Level - Default: High

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Commented example only. These level labels do not document a per-mode implementation or an automatic performance improvement. gpu_level’s inline claim that the engine always sets 2 conflicts with the dump’s default 3 and is unverified.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-gpu_mem_level"></a>
## `ConVars/gpu_mem_level`

Valve console help: Memory Level - Default: High

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (disabled, [L806](../../../stable-config/gameinfo.gi#L806)) |
| Experimental | `1` (disabled, [L806](../../../experimental-config/gameinfo.gi#L806)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (disabled, [L981](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L981)) |

**Valve registration:** default `2`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Memory Level - Default: High

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Commented example only. These level labels do not document a per-mode implementation or an automatic performance improvement. gpu_level’s inline claim that the engine always sets 2 conflicts with the dump’s default 3 and is unverified.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-ik_fabrik_align_chain"></a>
## `ConVars/ik_fabrik_align_chain`

Name suggests controlling FABRIK chain alignment; Valve provides no specific help, so precise algorithm and side effects remain unknown.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L773](../../../stable-config/gameinfo.gi#L773)) |
| Experimental | `1` (active, [L773](../../../experimental-config/gameinfo.gi#L773)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L948](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L948)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly replicated`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained 1 equals the declared true default. The inherited stable comment says it disables alignment, which contradicts the boolean value; no disabling claim is justified.

**Benefits and trade-offs:** Possible pose, foot-contact, slope, or motion changes need visual comparison. The flags are replicated, so an online local override cannot be assumed. No isolated FPS benefit or absence of animation artifacts is established.

**Applicability and effectiveness:** No renderer-specific applicability found. Replicated: server authority may replace a local request online; startup assignment does not prove online value. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/59); [evidence 4](https://github.com/ghempy53/deadlock-config/pull/60).

<a id="setting-convars-ik_final_fixup_enable"></a>
## `ConVars/ik_final_fixup_enable`

Name suggests controlling a final IK correction pass; Valve provides no specific help, so precise algorithm and side effects remain unknown.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L774](../../../stable-config/gameinfo.gi#L774)) |
| Experimental | `0` (active, [L774](../../../experimental-config/gameinfo.gi#L774)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L949](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L949)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly replicated`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock; the owner accepts its animation trade-offs (2026-10-15). The 4.1 sync removed upstream's IK-off and foot-lock-off blocks; this line stays because upstream keeps it.

**Benefits and trade-offs:** Possible pose, foot-contact, slope, or motion changes need visual comparison. The flags are replicated, so an online local override cannot be assumed. No isolated FPS benefit or absence of animation artifacts is established.

**Applicability and effectiveness:** No renderer-specific applicability found. Replicated: server authority may replace a local request online; startup assignment does not prove online value. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/59); [evidence 4](https://github.com/ghempy53/deadlock-config/pull/60).

<a id="setting-convars-instant_replay"></a>
## `ConVars/instant_replay`

Enables instant-replay recording.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (disabled, [L967](../../../stable-config/gameinfo.gi#L967)) |
| Experimental | `true` (disabled, [L967](../../../experimental-config/gameinfo.gi#L967)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (disabled, [L1142](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1142)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Enable instant replay recording.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Commented true retains default intent. Upstream warns that disabling recording leaves idle animations in replays; neither that observation nor a cost reduction was tested.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-iv_parallel_restore"></a>
## `ConVars/iv_parallel_restore`

Name suggests concurrent restoration of interpolated variables; the dump provides no help. Valve’s stock gameinfo explicitly enables it.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L1258](../../../stable-config/gameinfo.gi#L1258)) |
| Experimental | `1` (active, [L1258](../../../experimental-config/gameinfo.gi#L1258)) |
| Stock gameinfo override | `1` (active, [L609](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L609)) |
| OptimizationLock pinned upstream | `1` (active, [L1433](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1433)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retained stock behavior; exact workload and restart/runtime behavior are undocumented in the inspected sources.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-minimap_trooper_update_rate_hz"></a>
## `ConVars/minimap_trooper_update_rate_hz`

The name identifies a minimap update rate in hertz, but the dump supplies no further help about the update path.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `2` (active, [L656](../../../stable-config/gameinfo.gi#L656)) |
| Experimental | `2` (active, [L656](../../../experimental-config/gameinfo.gi#L656)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `2` (active, [L843](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L843)) |

**Valve registration:** default `5`; bounds `not declared … not declared`; flags `developmentonly gamedll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Stable adopted 2 from upstream 3.6; experimental had no assignment until its 2026-10-27 reset to stable. The declared default is 5.

**Benefits and trade-offs:** These are server-module-only registrations. A local client file cannot set the remote match’s update cadence; possible local-server savings and marker staleness are unmeasured.

**Applicability and effectiveness:** No renderer-specific applicability found. Registered in the game/server module; a client file is not evidence of changing an online server. Local/listen-server behavior needs checking. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/75).

<a id="setting-convars-minimap_update_rate_hz"></a>
## `ConVars/minimap_update_rate_hz`

The name identifies a minimap update rate in hertz, but the dump supplies no further help about the update path.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `10` (active, [L1151](../../../stable-config/gameinfo.gi#L1151)) |
| Experimental | `10` (active, [L1151](../../../experimental-config/gameinfo.gi#L1151)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `10` (active, [L1326](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1326)) |

**Valve registration:** default `30`; bounds `not declared … not declared`; flags `developmentonly gamedll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** These are server-module-only registrations. A local client file cannot set the remote match’s update cadence; possible local-server savings and marker staleness are unmeasured.

**Applicability and effectiveness:** No renderer-specific applicability found. Registered in the game/server module; a client file is not evidence of changing an online server. Local/listen-server behavior needs checking. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-movement_stats_debug_draw"></a>
## `ConVars/movement_stats_debug_draw`

Name suggests drawing movement statistics; no descriptive help.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (disabled, [L969](../../../stable-config/gameinfo.gi#L969)) |
| Experimental | `true` (disabled, [L969](../../../experimental-config/gameinfo.gi#L969)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (disabled, [L1144](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1144)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `cheat gamedll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Commented server-side cheat/debug example; not a gameplay optimization.

**Applicability and effectiveness:** No renderer-specific applicability found. Registered in the game/server module; a client file is not evidence of changing an online server. Local/listen-server behavior needs checking. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two cheat-flagged lines read this file's values in a local session (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)); online values are untested. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-music_hideout_debug_enabled"></a>
## `ConVars/music_hideout_debug_enabled`

Displays Hideout music-manager debug information.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (disabled, [L1005](../../../stable-config/gameinfo.gi#L1005)) |
| Experimental | `true` (disabled, [L1005](../../../experimental-config/gameinfo.gi#L1005)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (disabled, [L1180](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1180)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Displays music manager debug info for hideout.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** Commented only; no performance effect is established.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-nav_edit_use_camera"></a>
## `ConVars/nav_edit_use_camera`

Camera-related navigation-editor toggle; exact mode is not described.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L701](../../../stable-config/gameinfo.gi#L701)) |
| Experimental | `0` (active, [L701](../../../experimental-config/gameinfo.gi#L701)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L876](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L876)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat gamedll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** This is a cheat-flagged server navigation-editing setting. No evidence makes it an ordinary player camera optimization.

**Applicability and effectiveness:** No renderer-specific applicability found. Registered in the game/server module; a client file is not evidence of changing an online server. Local/listen-server behavior needs checking. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two cheat-flagged lines read this file's values in a local session (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)); online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-nav_gen_connect_dist_a"></a>
## `ConVars/nav_gen_connect_dist_a`

Name suggests a navigation-generation connection distance; exact units/algorithm are not documented.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `2.0` (active, [L1194](../../../stable-config/gameinfo.gi#L1194)) |
| Experimental | `2.0` (active, [L1194](../../../experimental-config/gameinfo.gi#L1194)) |
| Stock gameinfo override | `2.0` (active, [L545](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L545)) |
| OptimizationLock pinned upstream | `2.0` (active, [L1369](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1369)) |

**Valve registration:** default `1`; bounds `not declared … not declared`; flags `cheat gamedll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains Valve stock 2.0. Server navigation-generation/tooling use is distinct from ordinary client match performance.

**Applicability and effectiveness:** No renderer-specific applicability found. Registered in the game/server module; a client file is not evidence of changing an online server. Local/listen-server behavior needs checking. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two cheat-flagged lines read this file's values in a local session (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)); online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-nav_obstruction_async_update"></a>
## `ConVars/nav_obstruction_async_update`

Name suggests asynchronous navigation-obstruction updates; no detailed help.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L1152](../../../stable-config/gameinfo.gi#L1152)) |
| Experimental | `true` (active, [L1152](../../../experimental-config/gameinfo.gi#L1152)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L1327](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1327)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `developmentonly gamedll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Server-module-only experiment; a local client file cannot reduce remote server navigation work.

**Applicability and effectiveness:** No renderer-specific applicability found. Registered in the game/server module; a client file is not evidence of changing an online server. Local/listen-server behavior needs checking. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-net_gather_child_fields_only"></a>
## `ConVars/net_gather_child_fields_only`

Restricts GatherSendProxyResults traversal to struct and array fields instead of scalar fields.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L1317](../../../stable-config/gameinfo.gi#L1317)) |
| Experimental | `1` (active, [L1317](../../../experimental-config/gameinfo.gi#L1317)) |
| Stock gameinfo override | `1` (active, [L667](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L667)) |
| OptimizationLock pinned upstream | `1` (active, [L1492](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1492)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `release`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** GatherSendProxyResults only walks struct and array fields, skipping scalar fields.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Stock optimization intent is evident from help; network bandwidth or client frame-time savings are not measured.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-parallel_perform_invalidate_physics"></a>
## `ConVars/parallel_perform_invalidate_physics`

Name suggests parallel physics invalidation; no detailed help is provided. The active value is present in Valve’s own stock gameinfo.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (disabled, [L1025](../../../stable-config/gameinfo.gi#L1025)); `1` (active, [L1311](../../../stable-config/gameinfo.gi#L1311)) |
| Experimental | `false` (disabled, [L1025](../../../experimental-config/gameinfo.gi#L1025)); `1` (active, [L1311](../../../experimental-config/gameinfo.gi#L1311)) |
| Stock gameinfo override | `1` (active, [L662](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L662)) |
| OptimizationLock pinned upstream | `false` (disabled, [L1200](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1200)); `1` (active, [L1486](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1486)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll developmentonly gamedll replicated`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retained stock behavior; correctness, work distribution, and online replicated value are not established by this audit.

**Applicability and effectiveness:** No renderer-specific applicability found. Replicated: server authority may replace a local request online; startup assignment does not prove online value. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Only the active occurrences request a value. The disabled examples do not cancel them. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-parallel_update_surrounding_bounds_in_spatial_partition_update"></a>
## `ConVars/parallel_update_surrounding_bounds_in_spatial_partition_update`

Name suggests parallel surrounding-bounds updates; no detailed help is provided. The active value is present in Valve’s own stock gameinfo.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L1308](../../../stable-config/gameinfo.gi#L1308)) |
| Experimental | `1` (active, [L1308](../../../experimental-config/gameinfo.gi#L1308)) |
| Stock gameinfo override | `1` (active, [L659](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L659)) |
| OptimizationLock pinned upstream | `1` (active, [L1483](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1483)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll developmentonly gamedll replicated`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retained stock behavior; correctness, work distribution, and online replicated value are not established by this audit.

**Applicability and effectiveness:** No renderer-specific applicability found. Replicated: server authority may replace a local request online; startup assignment does not prove online value. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-particle_cluster_nodraw"></a>
## `ConVars/particle_cluster_nodraw`

Registered replicated particle-cluster drawing switch. Exact cluster scope and online authority remain undocumented.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (disabled, [L1024](../../../stable-config/gameinfo.gi#L1024)) |
| Experimental | `1` (disabled, [L1024](../../../experimental-config/gameinfo.gi#L1024)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (disabled, [L1199](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1199)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly gamedll replicated`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Changing particle quality or scheduling can affect ability readability and effect timing as well as CPU/GPU work. No general FPS or latency benefit was measured.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Replicated: server authority may replace a local request online; startup assignment does not prove online value. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-particle_cluster_use_collision_hulls"></a>
## `ConVars/particle_cluster_use_collision_hulls`

Registered replicated particle-cluster collision-hull switch. No evidence supports the stable inline claim that it controls particles passing through each other.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (disabled, [L1015](../../../stable-config/gameinfo.gi#L1015)) |
| Experimental | `false` (disabled, [L1015](../../../experimental-config/gameinfo.gi#L1015)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (disabled, [L1190](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1190)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly gamedll replicated`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository. This is intentionally commented documentation or a candidate experiment, not an active assignment.

**Benefits and trade-offs:** Changing particle quality or scheduling can affect ability readability and effect timing as well as CPU/GPU work. No general FPS or latency benefit was measured.

**Applicability and effectiveness:** Intended for the client rendering path; exact DX11/Vulkan equivalence is unverified. Replicated: server authority may replace a local request online; startup assignment does not prove online value. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; low for detailed purpose and runtime effect. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-phys_agg_world_compounds"></a>
## `ConVars/phys_agg_world_compounds`

Name suggests aggregate world physics compounds; no detailed help is provided. The active value is present in Valve’s own stock gameinfo.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1312](../../../stable-config/gameinfo.gi#L1312)) |
| Experimental | `0` (active, [L1312](../../../experimental-config/gameinfo.gi#L1312)) |
| Stock gameinfo override | `0` (active, [L663](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L663)) |
| OptimizationLock pinned upstream | `0` (active, [L1487](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1487)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll developmentonly gamedll replicated`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retained stock behavior; correctness, work distribution, and online replicated value are not established by this audit.

**Applicability and effectiveness:** No renderer-specific applicability found. Replicated: server authority may replace a local request online; startup assignment does not prove online value. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-phys_batch_ray_test"></a>
## `ConVars/phys_batch_ray_test`

Name suggests batched physics ray testing; the dump has no descriptive help. Exact scheduling and interaction with current Deadlock physics are unresolved.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `16` (disabled, [L976](../../../stable-config/gameinfo.gi#L976)) |
| Experimental | `16` (disabled, [L976](../../../experimental-config/gameinfo.gi#L976)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `16` (disabled, [L1151](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1151)) |

**Valve registration:** default `0`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** A name containing threaded or batch is not evidence of a speedup. Test stability and workload only if proposing to change its preserved value.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-phys_cull_internal_mesh_contacts"></a>
## `ConVars/phys_cull_internal_mesh_contacts`

Name suggests culling physics contacts against internal mesh edges; the dump gives no help text. Valve added it to its own stock gameinfo tail at build 6905.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L1314](../../../stable-config/gameinfo.gi#L1314)) |
| Experimental | `1` (active, [L1314](../../../experimental-config/gameinfo.gi#L1314)) |
| Stock gameinfo override | `1` (active, [L664](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L664)) |
| OptimizationLock pinned upstream | `1` (active, [L1489](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1489)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `defensive developmentonly replicated`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains Valve's stock assignment (build 6905, GameTracking 37c2518), which OptimizationLock 4.2 copied into its stock-tail block; both configs took it on 2026-12-12. Upstream 4.0 had written true in its main block until 4.1 removed that line.

**Benefits and trade-offs:** Retained stock behavior; the declared default is false. Correctness and cost effects are undocumented. Registered replicated, so on Valve's match servers the server's value most likely applies (unverified).

**Applicability and effectiveness:** No renderer-specific applicability found. Replicated: server authority may replace a local request online; startup assignment does not prove online value. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for the stock assignment and registration; low for functional meaning and applied runtime effect. Static file, dump, upstream and stock review only. No in-game test or measured FPS result.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt); [evidence 2](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L664); [evidence 3](https://github.com/Sqooky/OptimizationLock/blob/3829767a256503c70fdf41994157fa328d31fd8f/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-phys_dynamic_scaling"></a>
## `ConVars/phys_dynamic_scaling`

Physics dynamic-scaling switch with no explanatory help. A false example is intentionally disabled.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (disabled, [L948](../../../stable-config/gameinfo.gi#L948)) |
| Experimental | `false` (disabled, [L948](../../../experimental-config/gameinfo.gi#L948)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (disabled, [L1123](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1123)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat clientdll gamedll replicated`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Removed from active upstream settings in the 3.5.3 adoption; inherited comments report that false broke shooting holiday barrels.

**Benefits and trade-offs:** Commented only; the reported gameplay failure was not reproduced here. Replicated and cheat flags also limit conclusions about local online control.

**Applicability and effectiveness:** No renderer-specific applicability found. Replicated: server authority may replace a local request online; startup assignment does not prove online value. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two cheat-flagged lines read this file's values in a local session (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)); online values are untested. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/61).

<a id="setting-convars-phys_threaded_cloth_bone_update"></a>
## `ConVars/phys_threaded_cloth_bone_update`

Name suggests threaded cloth-bone updates; the dump has no descriptive help. Exact scheduling and interaction with current Deadlock physics are unresolved.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (disabled, [L1021](../../../stable-config/gameinfo.gi#L1021)) |
| Experimental | `1` (disabled, [L1021](../../../experimental-config/gameinfo.gi#L1021)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (disabled, [L1196](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1196)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly gamedll replicated`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** A name containing threaded or batch is not evidence of a speedup. Test stability and workload only if proposing to change its preserved value.

**Applicability and effectiveness:** No renderer-specific applicability found. Replicated: server authority may replace a local request online; startup assignment does not prove online value. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-phys_threaded_kinematic_bone_update"></a>
## `ConVars/phys_threaded_kinematic_bone_update`

Name suggests threaded kinematic-bone updates; the dump has no descriptive help. Exact scheduling and interaction with current Deadlock physics are unresolved.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (disabled, [L1022](../../../stable-config/gameinfo.gi#L1022)) |
| Experimental | `1` (disabled, [L1022](../../../experimental-config/gameinfo.gi#L1022)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (disabled, [L1197](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1197)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly gamedll replicated`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** A name containing threaded or batch is not evidence of a speedup. Test stability and workload only if proposing to change its preserved value.

**Applicability and effectiveness:** No renderer-specific applicability found. Replicated: server authority may replace a local request online; startup assignment does not prove online value. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-phys_threaded_transform_update"></a>
## `ConVars/phys_threaded_transform_update`

Name suggests threaded transform updates; the dump has no descriptive help. Exact scheduling and interaction with current Deadlock physics are unresolved.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (disabled, [L1023](../../../stable-config/gameinfo.gi#L1023)) |
| Experimental | `1` (disabled, [L1023](../../../experimental-config/gameinfo.gi#L1023)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (disabled, [L1198](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1198)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly gamedll replicated`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** A name containing threaded or batch is not evidence of a speedup. Test stability and workload only if proposing to change its preserved value.

**Applicability and effectiveness:** No renderer-specific applicability found. Replicated: server authority may replace a local request online; startup assignment does not prove online value. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-props_break_max_pieces_perframe"></a>
## `ConVars/props_break_max_pieces_perframe`

Caps breakable prop pieces created per frame; Valve documents -1 as using the model default.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L775](../../../stable-config/gameinfo.gi#L775)) |
| Experimental | `0` (active, [L775](../../../experimental-config/gameinfo.gi#L775)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L950](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L950)) |

**Valve registration:** default `16`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly gamedll replicated`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Maximum prop breakable piece count per frame (-1 = model default)

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Owner explicitly retained requested 0 with the October 15 baseline. This is a debris-reduction preference, not a guaranteed performance improvement.

**Benefits and trade-offs:** The help specifies -1 for model defaults. The piece count at zero and online behavior remain unknown.

**Applicability and effectiveness:** No renderer-specific applicability found. Replicated: server authority may replace a local request online; startup assignment does not prove online value. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/ghempy53/deadlock-config/pull/60).

<a id="setting-convars-ragdoll_parallel_pose_control"></a>
## `ConVars/ragdoll_parallel_pose_control`

Name suggests parallel ragdoll pose control; the dump has no descriptive help. Exact scheduling and interaction with current Deadlock physics are unresolved.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (disabled, [L1011](../../../stable-config/gameinfo.gi#L1011)) |
| Experimental | `1` (disabled, [L1011](../../../experimental-config/gameinfo.gi#L1011)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (disabled, [L1186](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1186)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly gamedll replicated`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Intentionally commented documentation/example; it contributes no active assignment. Original per-setting reason for retaining the example is not documented beyond upstream comments.

**Benefits and trade-offs:** A name containing threaded or batch is not evidence of a speedup. Test stability and workload only if proposing to change its preserved value.

**Applicability and effectiveness:** No renderer-specific applicability found. Replicated: server authority may replace a local request online; startup assignment does not prove online value. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-rate-default"></a>
## `ConVars/rate/default`

Structured gameinfo default metadata for rate; this is not a separate ConVar named default. Declares a game-specific default override, distinct from the console registration default.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `786432` (active, [L1172](../../../stable-config/gameinfo.gi#L1172)) |
| Experimental | `786432` (active, [L1172](../../../experimental-config/gameinfo.gi#L1172)) |
| Stock gameinfo override | `786432` (active, [L523](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L523)) |
| OptimizationLock pinned upstream | `786432` (active, [L1347](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1347)) |

**Parent ConVar `rate` registration:** default `80000`; bounds `not declared … not declared`; flags `archive userinfo`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Min bytes/sec the host can receive data

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains the pinned stock gameinfo assignment. No repository-specific optimization rationale is documented or needed for retaining it.

**Benefits and trade-offs:** No measured FPS, memory or latency benefit is established. Tool settings can alter compiled assets when used in a build; metadata changes can affect initialization and compatibility. Preserve the owner-approved file until individually tested.

**Applicability and effectiveness:** Applies to the parent ConVar registration/settings object. Exact load order versus saved values is unverified. No client/server module scope is established by these flags alone. A saved value may supersede the file. Five archive names matched saved values on one profile (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Check launch options and persistence separately. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** Stock/upstream assignment observed in pinned files; inferred or unknown semantics are explicitly labelled. Static source comparison only; no in-game or tool-build test performed in this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi#L523); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi#L1367).

<a id="setting-convars-rate-max"></a>
## `ConVars/rate/max`

Structured gameinfo max metadata for rate; this is not a separate ConVar named max. Declares an upper bound override.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1000000` (active, [L1173](../../../stable-config/gameinfo.gi#L1173)) |
| Experimental | `1000000` (active, [L1173](../../../experimental-config/gameinfo.gi#L1173)) |
| Stock gameinfo override | `1000000` (active, [L524](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L524)) |
| OptimizationLock pinned upstream | `1000000` (active, [L1348](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1348)) |

**Parent ConVar `rate` registration:** default `80000`; bounds `not declared … not declared`; flags `archive userinfo`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Min bytes/sec the host can receive data

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains the pinned stock gameinfo assignment. No repository-specific optimization rationale is documented or needed for retaining it.

**Benefits and trade-offs:** No measured FPS, memory or latency benefit is established. Tool settings can alter compiled assets when used in a build; metadata changes can affect initialization and compatibility. Preserve the owner-approved file until individually tested.

**Applicability and effectiveness:** Applies to the parent ConVar registration/settings object. Exact load order versus saved values is unverified. No client/server module scope is established by these flags alone. A saved value may supersede the file. Five archive names matched saved values on one profile (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Check launch options and persistence separately. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** Stock/upstream assignment observed in pinned files; inferred or unknown semantics are explicitly labelled. Static source comparison only; no in-game or tool-build test performed in this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi#L524); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi#L1368).

<a id="setting-convars-rate-min"></a>
## `ConVars/rate/min`

Structured gameinfo min metadata for rate; this is not a separate ConVar named min. Declares a lower bound override for rate (registered archive userinfo, default 80000).

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `133120` (active, [L1171](../../../stable-config/gameinfo.gi#L1171)) |
| Experimental | `133120` (active, [L1171](../../../experimental-config/gameinfo.gi#L1171)) |
| Stock gameinfo override | `133120` (active, [L522](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L522)) |
| OptimizationLock pinned upstream | `133120` (active, [L1346](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1346)) |

**Parent ConVar `rate` registration:** default `80000`; bounds `not declared … not declared`; flags `archive userinfo`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Min bytes/sec the host can receive data

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains the pinned stock gameinfo assignment. Valve raised it from 98304 to 133120 in build 6863 (stock sv_minrate moved with it); both configs took 133120 on 2026-11-20 with the build 6864 repin. OptimizationLock's clean stock copy took 133120 in b29993a and its main config followed in 4.1 (ff494a9). No repository-specific optimization rationale is documented or needed for retaining stock.

**Benefits and trade-offs:** No measured FPS, memory or latency benefit is established. Tool settings can alter compiled assets when used in a build; metadata changes can affect initialization and compatibility. Preserve the owner-approved file until individually tested.

**Applicability and effectiveness:** Applies to the parent ConVar registration/settings object. Exact load order versus saved values is unverified. No client/server module scope is established by these flags alone. A saved value may supersede the file. Five archive names matched saved values on one profile (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Check launch options and persistence separately. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** Stock/upstream assignment observed in pinned files; inferred or unknown semantics are explicitly labelled. Static source comparison only. Whether a saved rate below 133120 is raised at startup is untested.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/8e7a86aac3fc547d33b02169b352e812702e1d4c/game/citadel/gameinfo.gi#L522); [evidence 2](https://github.com/SteamTracking/GameTracking-Deadlock/commit/10c3b1ddab77d16249cc5fbeffffad84315432cc); [evidence 3](https://github.com/Sqooky/OptimizationLock/commit/b29993a80c01c4bea79273f0a035e93bad4607d1); [evidence 4](https://github.com/Sqooky/OptimizationLock/blob/895b7d43ff35ce7dd7f1eeb900fd0fb20988a755/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-rope_collide"></a>
## `ConVars/rope_collide`

Valve console help: Collide rope with the world

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1121](../../../stable-config/gameinfo.gi#L1121)) |
| Experimental | `0` (active, [L1121](../../../experimental-config/gameinfo.gi#L1121)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1296](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1296)) |

**Valve registration:** default `1`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Collide rope with the world

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Inherited zero aims to reduce rope collision, smoothing, subdivision, or wind work. Actual Deadlock consumers and interaction with r_drawropes false are unverified; do not assume traversal ziplines use this renderer or that zero is safe for every field.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-rope_smooth_enlarge"></a>
## `ConVars/rope_smooth_enlarge`

Valve console help: How much to enlarge ropes in screen space for antialiasing effect

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1122](../../../stable-config/gameinfo.gi#L1122)) |
| Experimental | `0` (active, [L1122](../../../experimental-config/gameinfo.gi#L1122)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1297](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1297)) |

**Valve registration:** default `1.4`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** How much to enlarge ropes in screen space for antialiasing effect

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Inherited zero aims to reduce rope collision, smoothing, subdivision, or wind work. Actual Deadlock consumers and interaction with r_drawropes false are unverified; do not assume traversal ziplines use this renderer or that zero is safe for every field.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-rope_smooth_maxalpha"></a>
## `ConVars/rope_smooth_maxalpha`

Valve console help: Alpha for rope antialiasing effect

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1123](../../../stable-config/gameinfo.gi#L1123)) |
| Experimental | `0` (active, [L1123](../../../experimental-config/gameinfo.gi#L1123)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1298](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1298)) |

**Valve registration:** default `0.5`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Alpha for rope antialiasing effect

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Inherited zero aims to reduce rope collision, smoothing, subdivision, or wind work. Actual Deadlock consumers and interaction with r_drawropes false are unverified; do not assume traversal ziplines use this renderer or that zero is safe for every field.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-rope_smooth_maxalphawidth"></a>
## `ConVars/rope_smooth_maxalphawidth`

Name suggests the screen-space width associated with maximum smoothing alpha, but Valve provides no explanatory help or zero semantics.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1124](../../../stable-config/gameinfo.gi#L1124)) |
| Experimental | `0` (active, [L1124](../../../experimental-config/gameinfo.gi#L1124)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1299](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1299)) |

**Valve registration:** default `1.75`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Inherited zero aims to reduce rope collision, smoothing, subdivision, or wind work. Actual Deadlock consumers and interaction with r_drawropes false are unverified; do not assume traversal ziplines use this renderer or that zero is safe for every field.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-rope_smooth_minalpha"></a>
## `ConVars/rope_smooth_minalpha`

Valve console help: Alpha for rope antialiasing effect

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1125](../../../stable-config/gameinfo.gi#L1125)) |
| Experimental | `0` (active, [L1125](../../../experimental-config/gameinfo.gi#L1125)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1300](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1300)) |

**Valve registration:** default `0.2`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Alpha for rope antialiasing effect

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Inherited zero aims to reduce rope collision, smoothing, subdivision, or wind work. Actual Deadlock consumers and interaction with r_drawropes false are unverified; do not assume traversal ziplines use this renderer or that zero is safe for every field.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-rope_smooth_minwidth"></a>
## `ConVars/rope_smooth_minwidth`

Valve console help: When using smoothing, this is the min screenspace width it lets a rope shrink to

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1126](../../../stable-config/gameinfo.gi#L1126)) |
| Experimental | `0` (active, [L1126](../../../experimental-config/gameinfo.gi#L1126)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1301](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1301)) |

**Valve registration:** default `0.3`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** When using smoothing, this is the min screenspace width it lets a rope shrink to

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Inherited zero aims to reduce rope collision, smoothing, subdivision, or wind work. Actual Deadlock consumers and interaction with r_drawropes false are unverified; do not assume traversal ziplines use this renderer or that zero is safe for every field.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-rope_subdiv"></a>
## `ConVars/rope_subdiv`

Valve console help: Rope subdivision amount

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1127](../../../stable-config/gameinfo.gi#L1127)) |
| Experimental | `0` (active, [L1127](../../../experimental-config/gameinfo.gi#L1127)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1302](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1302)) |

**Valve registration:** default `2`; bounds `0 … 8`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Rope subdivision amount

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Inherited zero aims to reduce rope collision, smoothing, subdivision, or wind work. Actual Deadlock consumers and interaction with r_drawropes false are unverified; do not assume traversal ziplines use this renderer or that zero is safe for every field.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-rope_wind_dist"></a>
## `ConVars/rope_wind_dist`

Valve console help: Don't use CPU applying small wind gusts to ropes when they're past this distance.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1128](../../../stable-config/gameinfo.gi#L1128)) |
| Experimental | `0` (active, [L1128](../../../experimental-config/gameinfo.gi#L1128)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L1303](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1303)) |

**Valve registration:** default `1000`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Don't use CPU applying small wind gusts to ropes when they're past this distance.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Inherited zero aims to reduce rope collision, smoothing, subdivision, or wind work. Actual Deadlock consumers and interaction with r_drawropes false are unverified; do not assume traversal ziplines use this renderer or that zero is safe for every field.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-rtx_dynamic_blas"></a>
## `ConVars/rtx_dynamic_blas`

Allows dynamic ray-tracing acceleration structures for geometry using compute-shader skinning. This does not establish that current Deadlock gameplay uses ray tracing.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L853](../../../stable-config/gameinfo.gi#L853)) |
| Experimental | `false` (active, [L853](../../../experimental-config/gameinfo.gi#L853)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1028](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1028)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Allow dynamic BLAS creation for geometry going through the compute shader skinning path.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Only relevant when the corresponding ray-tracing infrastructure runs. Presence in this dump does not establish enabled gameplay ray tracing on either renderer. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-rtx_dynamic_blas_caching"></a>
## `ConVars/rtx_dynamic_blas_caching`

Reuses dynamic ray-tracing acceleration structures when geometry has not changed; relevance depends on an active ray-tracing path.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L854](../../../stable-config/gameinfo.gi#L854)) |
| Experimental | `true` (active, [L854](../../../experimental-config/gameinfo.gi#L854)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L1029](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1029)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Cache dynamic BLAS if geometry has not changed

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Only relevant when the corresponding ray-tracing infrastructure runs. Presence in this dump does not establish enabled gameplay ray tracing on either renderer. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-rtx_force_default_hitgroup"></a>
## `ConVars/rtx_force_default_hitgroup`

Uses default ray-hit shaders instead of specialized shaders for ray-traced geometry. Active gameplay use of that path remains unverified.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (active, [L855](../../../stable-config/gameinfo.gi#L855)) |
| Experimental | `true` (active, [L855](../../../experimental-config/gameinfo.gi#L855)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (active, [L1030](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1030)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Forces all ray traced geometry to use default hit shaders instead of specialized ones.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Potential cost and visual trade-offs depend on the active rendering path and scene. No current per-setting frame-time, memory, or visual measurement is available.

**Applicability and effectiveness:** Only relevant when the corresponding ray-tracing infrastructure runs. Presence in this dump does not establish enabled gameplay ray tracing on either renderer. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-rtx_texture_resolution"></a>
## `ConVars/rtx_texture_resolution`

Sets the texture resolution requested by the ray tracer. The captured declared default is numeric 512, not the stable inline true.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `64` (active, [L856](../../../stable-config/gameinfo.gi#L856)) |
| Experimental | `64` (active, [L856](../../../experimental-config/gameinfo.gi#L856)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `64` (active, [L1031](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1031)) |

**Valve registration:** default `512`; bounds `64 … 2048`; flags `defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Sets the texture resolution the raytracer will mark to stream in

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retained from OptimizationLock lineage. The pinned upstream file contains this key; its comments record intended rationale or experiments, not evidence that the setting improves this repository.

**Benefits and trade-offs:** Texture detail, sampling quality, memory pressure, and streaming I/O can trade against each other. Neither a larger pool nor coarser mips proves an FPS improvement; these are not guaranteed to be GPU-only costs.

**Applicability and effectiveness:** Only relevant when the corresponding ray-tracing infrastructure runs. Presence in this dump does not establish enabled gameplay ray tracing on either renderer. No client/server module scope is established by these flags alone. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/flags; moderate for purpose; runtime effect unverified. Static source and history review only; no game launch, matchmaking check, renderer comparison, or benchmark during this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-skeleton_instance_lod_optimization"></a>
## `ConVars/skeleton_instance_lod_optimization`

Valve describes an internal LOD-mask computation that forces every LOD group’s bones to compute; the name alone is misleading.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (disabled, [L1010](../../../stable-config/gameinfo.gi#L1010)) |
| Experimental | `false` (disabled, [L1010](../../../experimental-config/gameinfo.gi#L1010)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (disabled, [L1185](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1185)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll developmentonly gamedll replicated`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Compute LOD mask internally like since 2016, i.e. force all LOD groups' bones to compute

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** An active true line was inherited from OptimizationLock through 4.0; OptimizationLock 4.1 (ff494a9) removed it and both configs followed on 2026-11-30. Only the inherited disabled false line remains, so neither config requests a value and the live value is unknown. No owner benchmark or original rationale was recorded for the old true.

**Benefits and trade-offs:** Nothing is requested now; the disabled false equals the registered default. The earlier true could not be described as simply fewer bones or faster animation, and it was registered replicated, so its online effect was never established.

**Applicability and effectiveness:** No renderer-specific applicability found. Replicated: server authority may replace a local request online; startup assignment does not prove online value. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/Sqooky/OptimizationLock/blob/895b7d43ff35ce7dd7f1eeb900fd0fb20988a755/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-subtick_buttons_enabled"></a>
## `ConVars/subtick_buttons_enabled`

Registered input-button timing switch with no explanatory help.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** disabled.

| Source | Assignments in source order |
| --- | --- |
| Stable | `true` (disabled, [L1004](../../../stable-config/gameinfo.gi#L1004)) |
| Experimental | `true` (disabled, [L1004](../../../experimental-config/gameinfo.gi#L1004)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `true` (disabled, [L1179](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1179)) |

**Valve registration:** default `false`; bounds `not declared … not declared`; flags `clientdll defensive developmentonly`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Commented because upstream reports loss of movement on Windows with true.

**Benefits and trade-offs:** That compatibility report is unverified; the commented value contributes no active assignment.

**Applicability and effectiveness:** No renderer-specific applicability found. Client registration is captured; it does not establish startup load order or effectiveness. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Disabled in both current files: the written example makes no assignment. Other configuration layers may supply a value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-sv_hide_ent_in_pvs"></a>
## `ConVars/sv_hide_ent_in_pvs`

Name suggests a server entity visibility/PVS control; the dump has no explanatory help.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L1157](../../../stable-config/gameinfo.gi#L1157)) |
| Experimental | `1` (active, [L1157](../../../experimental-config/gameinfo.gi#L1157)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L1332](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1332)) |

**Valve registration:** default `-1`; bounds `not declared … not declared`; flags `developmentonly gamedll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Inherited 1 is a server-side experiment. A client file cannot control a remote server’s entity visibility or prove a local FPS gain.

**Applicability and effectiveness:** No renderer-specific applicability found. Registered in the game/server module; a client file is not evidence of changing an online server. Local/listen-server behavior needs checking. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-sv_lagcomp_filterbyviewangle"></a>
## `ConVars/sv_lagcomp_filterbyviewangle`

Filters lag-compensation targets by player view angle when enabled.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L1180](../../../stable-config/gameinfo.gi#L1180)) |
| Experimental | `false` (active, [L1180](../../../experimental-config/gameinfo.gi#L1180)) |
| Stock gameinfo override | `false` (active, [L531](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L531)) |
| OptimizationLock pinned upstream | `false` (active, [L1355](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1355)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `cheat gamedll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** If true, player pawn will filter lag compensation targets by their view angle.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains stock false. Server-side/cheat registration does not establish local online influence or a performance benefit.

**Applicability and effectiveness:** No renderer-specific applicability found. Registered in the game/server module; a client file is not evidence of changing an online server. Local/listen-server behavior needs checking. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Two cheat-flagged lines read this file's values in a local session (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)); online values are untested. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-sv_maxunlag"></a>
## `ConVars/sv_maxunlag`

Maximum lag-compensation window, in seconds.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0.500` (active, [L1178](../../../stable-config/gameinfo.gi#L1178)) |
| Experimental | `0.500` (active, [L1178](../../../experimental-config/gameinfo.gi#L1178)) |
| Stock gameinfo override | `0.500` (active, [L529](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L529)) |
| OptimizationLock pinned upstream | `0.500` (active, [L1353](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1353)) |

**Valve registration:** default `1`; bounds `0 … 1`; flags `gamedll release`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Maximum lag compensation in seconds

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains stock 0.500. This server-side limit is not the client’s ping, input latency, or interpolation delay.

**Applicability and effectiveness:** No renderer-specific applicability found. Registered in the game/server module; a client file is not evidence of changing an online server. Local/listen-server behavior needs checking. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-sv_maxunlag_player"></a>
## `ConVars/sv_maxunlag_player`

If positive, caps lag compensation for other human pawns after sv_maxunlag, according to Valve.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0.200` (active, [L1179](../../../stable-config/gameinfo.gi#L1179)) |
| Experimental | `0.200` (active, [L1179](../../../experimental-config/gameinfo.gi#L1179)) |
| Stock gameinfo override | `0.200` (active, [L530](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L530)) |
| OptimizationLock pinned upstream | `0.200` (active, [L1354](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1354)) |

**Valve registration:** default `-1`; bounds `not declared … 1`; flags `gamedll release`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** If >0, maximumum lag compensation used for other human pawns. Applied after sv_maxunlag!

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains stock 0.200. A client file cannot reconfigure a remote server; this is not a local latency optimization.

**Applicability and effectiveness:** No renderer-specific applicability found. Registered in the game/server module; a client file is not evidence of changing an online server. Local/listen-server behavior needs checking. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-sv_minrate"></a>
## `ConVars/sv_minrate`

Minimum bandwidth rate allowed by the server; 0 is unlimited according to the dump.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `133120` (active, [L1177](../../../stable-config/gameinfo.gi#L1177)) |
| Experimental | `133120` (active, [L1177](../../../experimental-config/gameinfo.gi#L1177)) |
| Stock gameinfo override | `133120` (active, [L528](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L528)) |
| OptimizationLock pinned upstream | `133120` (active, [L1352](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1352)) |

**Valve registration:** default `5000`; bounds `0 … 1000000`; flags `release replicated`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Min bandwidth rate allowed on server, 0 == unlimited

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains stock 133120 (Valve raised it from 98304 in build 6863; both configs followed on 2026-11-20). A local file cannot change a remote server’s replicated minimum; actual bandwidth and negotiation remain unverified.

**Applicability and effectiveness:** No renderer-specific applicability found. Replicated: server authority may replace a local request online; startup assignment does not prove online value. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/8e7a86aac3fc547d33b02169b352e812702e1d4c/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/8e7a86aac3fc547d33b02169b352e812702e1d4c/game/citadel/gameinfo.gi#L528); [evidence 4](https://github.com/SteamTracking/GameTracking-Deadlock/commit/10c3b1ddab77d16249cc5fbeffffad84315432cc).

<a id="setting-convars-sv_parallel_checktransmit"></a>
## `ConVars/sv_parallel_checktransmit`

Threaded entity transmit/PVS checking: 1 for listen servers, 2 for dedicated servers.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `2` (active, [L1316](../../../stable-config/gameinfo.gi#L1316)) |
| Experimental | `2` (active, [L1316](../../../experimental-config/gameinfo.gi#L1316)) |
| Stock gameinfo override | `2` (active, [L666](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L666)) |
| OptimizationLock pinned upstream | `2` (active, [L1491](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1491)) |

**Valve registration:** default `0`; bounds `not declared … not declared`; flags `gamedll release`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Set to 1 to use threaded checkentities for transmit/pvs on listen servers, 2 for dedicated servers.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retains stock 2. This does not mean two threads, and it is not a client rendering optimization.

**Applicability and effectiveness:** No renderer-specific applicability found. Registered in the game/server module; a client file is not evidence of changing an online server. Local/listen-server behavior needs checking. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-sv_remove_ent_from_pvs"></a>
## `ConVars/sv_remove_ent_from_pvs`

Name suggests a server entity visibility/PVS control; the dump has no explanatory help.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `1` (active, [L1158](../../../stable-config/gameinfo.gi#L1158)) |
| Experimental | `1` (active, [L1158](../../../experimental-config/gameinfo.gi#L1158)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `1` (active, [L1333](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1333)) |

**Valve registration:** default `0`; bounds `not declared … not declared`; flags `developmentonly gamedll`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Inherited 1 is a server-side experiment. A client file cannot control a remote server’s entity visibility or prove a local FPS gain.

**Applicability and effectiveness:** No renderer-specific applicability found. Registered in the game/server module; a client file is not evidence of changing an online server. Local/listen-server behavior needs checking. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-thread_pool_option"></a>
## `ConVars/thread_pool_option`

Selects an engine thread-pool option; Valve’s help does not define the numeric modes.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `4` (active, [L710](../../../stable-config/gameinfo.gi#L710)) |
| Experimental | `4` (active, [L710](../../../experimental-config/gameinfo.gi#L710)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `4` (active, [L885](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L885)) |

**Valve registration:** default `-1`; bounds `not declared … not declared`; flags `hidden release`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Thread pool option

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** OptimizationLock 3.8 changed the inherited 2 to 4; both configs take 4 with the 3.8 sync. The upstream comment maps 4 to GlobalThreadPoolMode auto_threads in boot.vcfg (2 removed the key) while still saying the value is -1; treat that mapping as upstream observation, not Valve documentation.

**Benefits and trade-offs:** Thread count, affinity, scheduler behavior, and benefit on the owner's 8-core, 16-thread CPU (SMT on; -threads 16 launch option) are unresolved. No reason to claim that 4 increases performance.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump and upstream review only (2026-11-02 sync). No in-game test or measured FPS/latency result.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/69a665c27524040072e66f7b7b4afdc57c6b320e/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/Sqooky/OptimizationLock/commit/01992b4ddd1b0dd2ff493770da2246f1e46dac05).

<a id="setting-convars-tv_enable_delta_frames"></a>
## `ConVars/tv_enable_delta_frames`

Controls whether broadcast/TV intermediate frames use delta storage. Valve explicitly states delta storage uses more CPU and substantially less memory.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `false` (active, [L1159](../../../stable-config/gameinfo.gi#L1159)) |
| Experimental | `false` (active, [L1159](../../../experimental-config/gameinfo.gi#L1159)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `false` (active, [L1334](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1334)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `release`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Indicates whether or not the tv should use delta frames for storage of intermediate frames. This takes more CPU but significantly less memory.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** The requested false aims to avoid delta-encoding CPU work but can increase TV storage memory use if that path is active. Ordinary client relevance is unresolved.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-update_all_keyframed_in_spatial_partition_update"></a>
## `ConVars/update_all_keyframed_in_spatial_partition_update`

Name suggests updating all keyframed objects during spatial partition updates; no detailed help is provided. The active value is present in Valve’s own stock gameinfo.

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** conditionally effective.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L1307](../../../stable-config/gameinfo.gi#L1307)) |
| Experimental | `0` (active, [L1307](../../../experimental-config/gameinfo.gi#L1307)) |
| Stock gameinfo override | `0` (active, [L658](https://github.com/SteamTracking/GameTracking-Deadlock/blob/f01138fa6ce761352d3e3cc76661d6b9731602ad/game/citadel/gameinfo.gi#L658)) |
| OptimizationLock pinned upstream | `0` (active, [L1482](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L1482)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `clientdll developmentonly gamedll replicated`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown.

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Retains a setting present in Valve’s pinned stock gameinfo. A difference from the declared dump default is not by itself a repository optimization. Check all listed occurrences for earlier conflicting values.

**Benefits and trade-offs:** Retained stock behavior; correctness, work distribution, and online replicated value are not established by this audit.

**Applicability and effectiveness:** No renderer-specific applicability found. Replicated: server authority may replace a local request online; startup assignment does not prove online value. Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for snapshot comparison; low for functional meaning and applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi); [evidence 3](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/game/citadel/gameinfo.gi).

<a id="setting-convars-violence_ablood"></a>
## `ConVars/violence_ablood`

Valve console help: Draw alien blood

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L785](../../../stable-config/gameinfo.gi#L785)) |
| Experimental | `0` (active, [L785](../../../experimental-config/gameinfo.gi#L785)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L960](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L960)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `archive`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Draw alien blood

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested 0 suppresses the corresponding blood/gib category if used. Deadlock hero/effect mapping to legacy human/alien categories is not documented; no FPS benefit is measured.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. A saved value may supersede the file. Five archive names matched saved values on one profile (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Check launch options and persistence separately. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-violence_agibs"></a>
## `ConVars/violence_agibs`

Valve console help: Show alien gib entities

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L786](../../../stable-config/gameinfo.gi#L786)) |
| Experimental | `0` (active, [L786](../../../experimental-config/gameinfo.gi#L786)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L961](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L961)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `archive`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Show alien gib entities

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested 0 suppresses the corresponding blood/gib category if used. Deadlock hero/effect mapping to legacy human/alien categories is not documented; no FPS benefit is measured.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. A saved value may supersede the file. Five archive names matched saved values on one profile (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Check launch options and persistence separately. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-violence_hblood"></a>
## `ConVars/violence_hblood`

Valve console help: Draw human blood

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L787](../../../stable-config/gameinfo.gi#L787)) |
| Experimental | `0` (active, [L787](../../../experimental-config/gameinfo.gi#L787)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L962](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L962)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `archive`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Draw human blood

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested 0 suppresses the corresponding blood/gib category if used. Deadlock hero/effect mapping to legacy human/alien categories is not documented; no FPS benefit is measured.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. A saved value may supersede the file. Five archive names matched saved values on one profile (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Check launch options and persistence separately. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).

<a id="setting-convars-violence_hgibs"></a>
## `ConVars/violence_hgibs`

Valve console help: Show human gib entities

**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** unresolved.

| Source | Assignments in source order |
| --- | --- |
| Stable | `0` (active, [L788](../../../stable-config/gameinfo.gi#L788)) |
| Experimental | `0` (active, [L788](../../../experimental-config/gameinfo.gi#L788)) |
| Stock gameinfo override | Not assigned |
| OptimizationLock pinned upstream | `0` (active, [L963](https://github.com/Sqooky/OptimizationLock/blob/235825230e0d1a2402fc4ce26ca2de7af5a38c0e/Sqooky%27s%20.gi/gameinfo.gi#L963)) |

**Valve registration:** default `true`; bounds `not declared … not declared`; flags `archive`. [Captured console metadata](https://raw.githubusercontent.com/SteamTracking/GameTracking-Deadlock/f01138fa6ce761352d3e3cc76661d6b9731602ad/DumpSource2/convars.txt).

**Console help:** Show human gib entities

**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.

**Why retained / provenance:** Inherited from OptimizationLock through the adopted stable baseline and subsequent syncs. Upstream inclusion documents provenance, not measured efficacy; an individual owner benchmark or original rationale is not recorded.

**Benefits and trade-offs:** Requested 0 suppresses the corresponding blood/gib category if used. Deadlock hero/effect mapping to legacy human/alien categories is not documented; no FPS benefit is measured.

**Applicability and effectiveness:** No renderer-specific applicability found. No client/server module scope is established by these flags alone. A saved value may supersede the file. Five archive names matched saved values on one profile (owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)). Check launch options and persistence separately. Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.

**Evidence / test status:** High for captured registration/default/flags; medium for declared purpose; low for applied runtime effect. Static file, dump, upstream and repository-history review only. No in-game test or measured FPS/latency result from this audit.

**Sources:** [evidence 1](https://github.com/SteamTracking/GameTracking-Deadlock/blob/e95b323b88d48c3fc4d80066ee603fb75060b248/DumpSource2/convars.txt); [evidence 2](https://github.com/Sqooky/OptimizationLock/blob/347a6694bd7779bafa66b339cd13435c90f1c2f3/Sqooky%27s%20.gi/gameinfo.gi).
