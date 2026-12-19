// OptimizationLock Ver. 4.2 by Sqooky with help from others (https://github.com/Sqooky/OptimizationLock, GPL-3.0).
// Experimental config of ghempy53/deadlock-config. Same settings as stable. Source notes in docs/CONFIGS.md.
// Stock values and registered defaults below refer to the build 6913 capture. Runtime effects need testing.


GameInfo
{
    game        "citadel"
    title       "Citadel"
    type        "multiplayer_only"
    nomodels    "1"
    nohimodel   "1"
    nocrosshair "0"
    hidden_maps
    {
        test_speakers "1"
        test_hardware "1"
    }
    nodegraph   "0"
    perfwizard  "0"
    tonemapping "0"
    GameData    "citadel.fgd"

    PGIVersion "48C04ECAFC6448F8D3F41F0AA3A15D065501751CF45FBE32DF6CB951BC4F7F6E"

    Localize
    {
        DuplicateTokensAssert "1"
    }

    SupportedLanguages
    {
        brazilian  "3"
        czech      "3"
        english    "3"
        french     "3"
        german     "3"
        italian    "3"
        indonesian "3"
        japanese   "3"
        koreana    "3"
        latam      "3"
        polish     "3"
        russian    "3"
        schinese   "3"
        spanish    "3"
        thai       "3"
        turkish    "3"
        ukrainian  "3"
    }

    FileSystem
    {
        //
        // Stock loader notes follow. The explicit Mod and Write paths below point to citadel.
        //
        // 1. For each "Game" search path, it adds a "GameBin" path, in <dir>\bin
        // 2. For each "Game" search path, it adds another "Game" path in front of it with _<language> at the end.
        //    For example: c:\hl2\cstrike on a french machine would get a c:\hl2\cstrike_french path added to it.
        // 3. If no "Mod" key, for the first "Game" search path, it adds a search path called "MOD".
        // 4. If no "Write" key, for the first "Game" search path, it adds a search path called "DEFAULT_WRITE_PATH".
        //

        //
        // Search paths are relative to the exe directory\..\
        //
        SearchPaths
        {
            // UI language paths come first in stock. This file repeats the same UI path below.
            // *LANGUAGE* will be replaced with the actual language name. If not running a specific language, these paths will not be mounted
            // These currently hold localized images containing text, so they need to follow the UI language, not the audio language.
            // When we ship localized VO, it should go in a separate Game_AudioLanguage path (e.g. citadel_vo_*LANGUAGE*)
            Game_UILanguage "citadel_*LANGUAGE*"

            // Game_LowViolence is the conditional low-violence path. The repeated UI path is separate.
            Game_UILanguage  "citadel_*LANGUAGE*"
            Game_LowViolence "citadel_lv"

            Mod   "citadel"
            Write "citadel"
            Game  "citadel/custom"
            Game  "citadel/addons"
            Game  "citadel"
            Game  "core"
        }

        LegacyUserSettingsPathID "MOD"
        UserSettingsPathID       "USRLOCAL" // Stock user settings path ID. No verified link to low-violence mode.
        // Owner observed video.txt in the Windows account folder below on build 6842.
        // Steam\userdata\<account-id>\1422450\local\cfg
        // Other platform and install paths unverified.

    }

    MaterialSystem2
    {
        RenderModes
        {
            game "Default"
            game "Forward"
            game "Deferred"
            game "Outline"
            game "Depth"
            game "FrontDepth"
            game "ShadowSilhouette"

            dev "ToolsVis"       // Visualization modes for all shaders (lighting only, normal maps only, etc.)
            dev "ToolsWireframe" // This should use the ToolsVis mode above instead of being its own mode\

            tools "ToolsUtil" // Meant to be used to render tools sceneobjects that are mod-independent, like the origin grid
        }
    }

    MaterialEditor
    {
        DefaultShader "environment_texture_set"
    }

    NetworkSystem
    {
        BetaUniverse
        {
            FakeLag            "40"
            FakeLoss           ".1"
            //FakeReorderPct   "0.05"
            //FakeReorderDelay "10"
            //FakeJitter       "low"
            // Stock beta settings disable the simulated jitter here.
            FakeReorderPct   "0"
            FakeReorderDelay "0"
            FakeJitter       "off"
        }

        SkipRedundantChangeCallbacks "1"
    }

    RenderSystem
    {
        GraphicsPipelineLibrary               "1"                       // No active stock entry. Engine default unknown. Precompiled shader behavior unverified.
        IndexBufferPoolSizeMB                 "128"                     // Stock 32.
        LowLatency                            "1"                       // Stock 1.
        MinStreamingPoolSizeMB                "500"                     // Stock 1024.
        MinStreamingPoolSizeMBTools           "2048"                    // Stock 2048.
        SwapChainSampleableDepth              "1"                       // No active stock entry. Engine default unknown.
        Use32BitDepthBuffer                   "0"                       // Stock 0.
        Use32BitDepthBufferWithoutStencil     "0"                       // Stock 0.
        UseReverseDepth                       "1"                       // Stock 1.
        VulkanAdditionalShaderCache           "vulkan_shader_cache.foz" // No active stock entry. Engine default unknown.
        VulkanDefrag                          "1"                       // Stock 1.
        VulkanMutableSwapchain                "1"                       // Stock 1.
        VulkanOnlyTestProbability             "0"                       // Stock 0. Probability units unverified.
        VulkanOnly_Linux                      "1"                       // No active stock entry. Engine default unknown.
        VulkanRequireDescriptorIndexing       "1"                       // Stock 1. Upstream reports a Wayland crash at zero. Cause unverified.
        VulkanRequireSubgroupWaveOpSupport    "1"                       // Stock 1.
        VulkanStagingPMBSizeLimitMB           "768"                     // Stock 384.
        VulkanSteamAppShaderCache             "1"                       // No active stock entry. Engine default unknown.
        VulkanSteamDownloadedShaderCache      "1"                       // No active stock entry. Engine default unknown.
        VulkanSteamShaderCache                "1"                       // No active stock entry. Engine default unknown.
        MaxPreloadTextureResolution           "0"                       // No active stock entry. Engine default unknown. Preload limit by name. Zero behavior unverified.
        AllowPartialMipChainImmediateTexLoads "1"                       //
        ExecuteQueuedCommandBuffers           "0"                       //
        VulkanRequireSM6                      "false"                   //
        MinDXLevel                            "80"                      //

    }

    NVNGX
    {
        AppID        "103371621"
        SupportsDLSS "1"
    }

    Engine2
    {
        HasModAppSystems "1"
        Capable64Bit     "1"
        URLName          "citadel"
        RenderingPipeline
        {
            SupportsMSAA  "0"
            DistanceField "1"
        }
        PauseSinglePlayerOnGameOverlay "1"
        PauseOnCtrlConsole             "0" // Stock requests no pause on Ctrl + console toggle.
        DefensiveConCommands           "0" // Stock 1. Effect on command handling and matchmaking unverified.
        DisableLoadingPlaque           "1"
        LocalServerClientAccess        "1"

        MapMaxCoord "32768"
    }

    ContentBuilder
    {
        ResourceCompilerDirectXUsesWARP "0"
    }

    SoundSystem
    {
        SteamAudioEnabled   "1"
        WaveDataCacheSizeMB "256"
        UsePlatTime         "1"
    }
    Sounds
    {
        HierarchicalEncodingFiles "1"
    }

    ToolsEnvironment
    {
        Engine   "Source 2"
        ToolsDir "../sdktools" // NOTE: Default Tools path. This is relative to the mod path.
    }

    pulse
    {
        pulse_enabled "1"
    }

    Hammer
    {
        fgd                           "citadel.fgd" // NOTE: This is relative to the 'game' path.
        GameFeatureSet                "Citadel"
        DefaultSolidEntity            "trigger_multiple"
        DefaultPointEntity            "info_player_start"
        NavMarkupEntity               "func_nav_markup"
        OverlayBoxSize                "8"
        TileMeshesEnabled             "1"
        RenderMode                    "ToolsVis"
        CreateRenderClusters          "1"
        DefaultMinDrawVolumeSize      "2048"
        DefaultMinTrianglesPerCluster "16384"
        TileGridSupportsBlendHeight   "1"
        TileGridBlendDefaultColor     "0 255 0"
        LoadScriptEntities            "0"
        UsesBakedLighting             "1"
        UseAnalyticGrid               "0"
        SupportsDisplacementMapping   "0"
        SteamAudioEnabled             "1"
        LatticeDeformerEnabled        "1"
        ShadowAtlasWidth              "16384"
        ShadowAtlasHeight             "16384"
        TimeSlicedShadowMapRendering  "1"
    }

    SoundTool
    {
        DefaultSoundEventType "src1_3d"

        SoundEventBaseOptions
        {
            Base.Announcer.VO.2d     ""
            Base.World.VO.Emitter.3d ""
            Base.Hero.VO.Ping.2d     ""
            Base.Hero.VO.2d          ""
            Base.Hero.VO.3d          ""
            Base.Hero.VO.Ability.3d  ""
            Base.Hero.VO.Ultimate.3d ""
            Base.Hero.VO.Dash.3d     ""
            Base.Hero.VO.Effort.3d   ""
            Base.Hero.VO.Pain.3d     ""
            Base.Hero.VO.Melee.3d    ""
            Base.Hero.VO.Death.3d    ""
        }
    }

    RenderPipelineAliases
    {
    }

    ResourceCompiler
    {

        ForceVulkanForMapBuild "1" // Map compilation setting. The owner launches the game with DX11.
        // Overrides of the default builders as specified in code, this controls which map builder steps
        // will be run when resource compiler is run for a map without specifiying any specific map builder
        // steps. Additionally this controls which builders are displayed in the hammer build dialog.
        DefaultMapBuilders
        {
            bakedlighting "1" // Enable lightmapping during compile time
            envmap        "0" // Disabled in stock. The stock comment cites a build issue.
            nav           "1" // Generate nav mesh data
            sareverb      "0" // Bake Steam Audio reverb
            sapaths       "0" // Bake Steam Audio pathing
            sacustomdata  "1" // Bake Steam Audio custom data
        }

        // Game specific steps run after the map has been built, in the order they are listed here
        GameSpecificPostMapBuildSteps
        {
            pve_nav_cache "1" // Bake the spots the PVE directors spawn things on
        }

        MeshCompiler
        {
            OptimizeForMeshlets       "1"
            TrianglesPerMeshlet       "64" // Stock comment gives 126 as the maximum. Compiler limit untested here.
            UseMikkTSpace             "1"
            EncodeVertexBuffer        "1"
            EncodeVertexBufferVersion "1"
            EncodeVertexBufferLevel   "3"
            EncodeIndexBuffer         "1"
            SplitDepthStream          "1"
        }

        WorldRendererBuilder
        {
            VisibilityGuidedMeshClustering     "1"
            MinimumTrianglesPerClusteredMesh   "8192"
            MinimumVerticesPerClusteredMesh    "8192"
            MinimumVolumePerClusteredMesh      "8192" // ~20x20x20 cube
            MaxPrecomputedVisClusterMembership "96"
            MaxCullingBoundsGroups             "128"
            UseAggregateInstances              "1"
            AggregateInstancingMeshlets        "1"
            BakePropsWithExtraVertexStreams    "1"
            MergeTranslucents                  "1"

            // Precomputed static shadowmaps for fog
            BakePrecomputedShadows                     "1"
            BakePrecomputedShadowsForDirectionalLights "0"
            BakePrecomputedDepthPyramids               "0"
            PrecomputedShadowmapAtlas                  "1" // Stock atlas for precomputed shadows without bindless support.
            PrecomputedShadowmapAtlasBorder            "1"
            PrecomputedShadowmapResolutionDefault      "0" // Stock 128 matches stock FogCachedShadowTileSizeTools. Both request 0 here.
        }

        BakedLighting
        {
            Version                          "5"
            ImportanceVolumeTransitionRegion "512" // distance we transition from high to low resolution charts
            LightmapChannels
            {
                direct_light_shadows          "1"
                debug_chart_color             "1"
                directional_irradiance_sh2_dc "1"

                directional_irradiance_sh2_lum
                {
                    CompressedFormat "DXT1"
                }
            }
            LightmapGutterSize   "2" // For bicubic filtering
            UseStaticLightProbes "0"
            LPVAtlas             "1"
        }

        SteamAudio
        {
            ReverbDefaults
            {
                GridGenerationType          "0" // 0: Automatic, Everywhere, 1: Automatic, Use Probe Generation Volume, 2: Manual
                FilterUsingVolumes          "1" // Filter Using Probe Exclusion Volumes ( boolean )
                FilterUsingNavMesh          "0" // Filter Using NavMesh
                GridSpacing                 "3.0"
                HeightAboveFloor            "1.5"
                RebakeOption                "0" // 0: cleanup, 1: manual, 2: auto
                NumRays                     "32768"
                NumBounces                  "64"
                IRDuration                  "1.0"
                AmbisonicsOrder             "1"
                ClusteringEnabled           "0"
                ClusteringCubemapResolution "16.0"
                ClusteringDepthThreshold    "10.0"
            }
            PathingDefaults
            {
                GridGenerationType "0" // 0: Automatic, Everywhere, 1: Automatic, Use Probe Generation Volume, 2: Manual
                FilterUsingVolumes "1" // Filter Using Probe Exclusion Volumes ( boolean )
                FilterUsingNavMesh "0" // Filter Using NavMesh
                GridSpacing        "3.0"
                HeightAboveFloor   "1.5"
                RebakeOption       "0" // 0: cleanup, 1: manual, 2: auto
                NumVisSamples      "1"
                ProbeVisRadius     "0"
                ProbeVisThreshold  "0.1"
                ProbeVisPathRange  "1000.0"
            }
            CustomDataDefaults
            {
                GridGenerationType         "0" // 0: Automatic, Everywhere, 1: Automatic, Use Probe Generation Volume, 2: Manual
                FilterUsingVolumes         "1" // Filter Using Probe Exclusion Volumes ( boolean )
                FilterUsingNavMesh         "1" // Filter Using NavMesh
                GridSpacing                "6"
                HeightAboveFloor           "1.5"
                RebakeOption               "0" // 0: cleanup, 1: manual, 2: auto
                BakeOcclusion              "0" // 0: Disabled, 1: Enabled
                BakeDimensions             "1" // 0: Disabled, 1: Enabled
                BakeMaterials              "0" // 0: Disabled, 1: Enabled
                OcclusionPathing           "1"
                OcclusionReflection        "0"
                OcclusionReflectionRays    "16384"
                OcclusionReflectionBounces "16"
                DimensionsOutsideThreshold "0.02"

            }
            ProbeGenerationVolumeDefaults
            {
                Spacing            "3.0"
                Height             "1.5"
                HeightSpacing      "12"
                UseForReverb       "0"
                UseForPathing      "0"
                UseForCustomData   "1"
                FilterUsingVolumes "1"
                FilterUsingNavMesh "1"
            }
        }
        SoundEventScripts
        {
            OmitMetadataAndLineText "1"
        }
        SoundStackScripts
        {
            CompileStacksStrict "1"
        }
        VisBuilder
        {
            MaxVisClusters                     "4096"
            PreMergeOpenSpaceDistanceThreshold "128.0"
            PreMergeOpenSpaceMaxDimension      "2048.0"
            PreMergeOpenSpaceMaxRatio          "8.0"
            PreMergeSmallRegionsSizeThreshold  "20.0"
        }

        VDataLocalization
        {
            GameOutputPath "resource/localization/citadel_vdata"
            TokenPrefix    "Citadel_VData_"
        }

        TextureCompiler
        {
            // CompressMinRatio         "95"
            // CompressMipsOnDisk       "1"
            // Compressor               "lz4"
            // PublicToolsDefaultMaxRes "2048"
            AllowNP2Textures            "1"
            AllowPanoramaMipGeneration  "1"
        }
    }

    Source1Import
    {
        forcevtxfileupconvert "1"
    }

    WorldRenderer
    {

        // ================= Environment maps and grass =================
        BindlessSceneObjectDesc      "CitadelBindlessDesc"
        EnvironmentMapCacheSizeTools "2"              // Stock 300. Likely a tool setting. Gameplay impact unknown.
        EnvironmentMapColorSpace     "linear"         // Stock linear. Stock color space. Accepted alternatives unknown.
        EnvironmentMapFaceSize       "256"            // Stock 256.
        EnvironmentMapFormat         "BC6H"           // Stock BC6H. Environment map format. Runtime alternatives unverified.
        EnvironmentMapMipProcessor   "GGXCubeMapBlur" // Stock GGXCubeMapBlur.
        EnvironmentMapPreviewFormat  "BC6H"           // Stock BC6H.
        EnvironmentMapRenderSize     "1024"           // Stock 1024.
        EnvironmentMapUseCubeArray   "1"              // Stock 1.
        EnvironmentMaps              "1"              // Stock 1.
        GrassCastsShadows            "0"              // Stock 1. Requests no grass shadows.


        // ================= Additional WorldRenderer settings =================
        // EnvironmentMapPreviewFormat "RGBA16161616F" // Disabled format example. No verified link to display HDR.
        AggregateInstanceStream        "1"             // No active stock entry. Consumer and default unverified.
        AggregateRTProxyDesc           "1"             // No active stock entry. Consumer and default unverified.
        AggregateSceneObjectDesc       "1"             // No active stock entry. Consumer and default unverified.
        AggregateVertexColorStream     "1"             // No active stock entry. Consumer and default unverified.
        EnvironmentMapCacheSize        "1024"          // No active stock entry. Consumer and default unverified.
        LPVEdgeBlending                "0"             // No active stock entry. Engine default unknown. Client strings mention WorldRenderer/LPVEdgeBlending. Shader behavior unverified.

    }

    SceneSystem
    {
        // ================= SceneSystem settings =================
        CSMCascadeResolution                        "0"          // Stock 2048.
        CubemapFog                                  "0"          // Stock 1.
        DefaultShadowTextureHeight                  "0"          // Stock 6144.
        DefaultShadowTextureWidth                   "0"          // Stock 6144.
        DisableLateAllocatedTransformBuffer         "1"          // No active stock entry. Engine default unknown.
        DynamicShadowResolution                     "1"          // Stock 1.
        FogCachedShadowAtlasHeightTools             "0"          // Stock 2048.
        FogCachedShadowAtlasWidthTools              "0"          // Stock 2048.
        FogCachedShadowTileSizeTools                "0"          // Stock 128.
        FogCachedShadowTileSize                     "0"          // No active stock entry. Engine default unknown.
        FrameBufferCopyFormat                       "R11G11B10F" // Stock R11G11B10F.
        GpuLightBinner                              "1"          // Stock 1.
        GpuLightBinnerSunLightFastPath              "1"          // Stock 1.
        HDRFrameBuffer                              "0"          // No active stock entry. Engine default unknown.
        LayerBatchThresholdFullsort                 "200"        // No active stock entry. Engine default unknown.
        MinimumLateAllocatedVertexCacheBufferSizeMB "64"         // No active stock entry. Engine default unknown.
        NonTexturedGradientFog                      "0"          // Stock 1.
        SunLightManagerCount                        "0"          // Stock 0.
        SunLightManagerCountTools                   "0"          // Stock 0.
        SunLightMaxCascadeSize                      "2"          // Stock 4.
        SunLightShadowRenderMode                    "Depth"      // Stock Depth.
        Tonemapping                                 "0"          // Stock 0.
        TransformTextureRowCount                    "1024"       // Stock 1024.
        TransformTextureRowCountToolsMode           "6144"       // Stock 6144.
        VolumetricFog                               "0"          // Stock 1.

        // ================= Additional SceneSystem settings =================
        FogCachedShadowTileMaxFilterRadius "0"     // No active stock entry. Engine default unknown.
        GpuLightBinnerBinLPVs              "false" // No active stock entry. Engine default unknown.
        HairShading                        "false" // No active stock entry. Engine default unknown.
        LightCookieAllocGranularity        "1"     // No active stock entry. Engine default unknown.
        LightCookieMinAllocSize            "0"     // No active stock entry. Engine default unknown.
        ParticleBufferSize                 "2048"  // No active stock entry. Engine default unknown.
        PunctualContactShadows             "0"     // No active stock entry. Engine default unknown.
        ShadowmapMaxFilterRadius           "0"     // No active stock entry. Engine default unknown.
        SparseShadowTrees                  "0"     // No active stock entry. Engine default unknown.




        WellKnownLightCookies
        {
            blank      "materials/effects/lightcookies/blank.vtex"
            flashlight "materials/effects/lightcookies/flashlight.vtex"
        }

        ComputeShaderSkinning "1"
    }

    NavSystem
    {
        NavTileSize   "128.0"
        NavCellSize   "1.5"
        NavCellHeight "2.0"

        // Hull definitions live in scripts/nav_hulls.vdata
        // Preset definitions live in scripts/nav_hulls_presets.vdata
        NavHullsPreset "default"

        NavRegionMinSize              "8"
        NavRegionMergeSize            "20"
        NavEdgeMaxLen                 "1200"
        NavEdgeMaxError               "51.0"
        NavVertsPerPoly               "4"
        NavDetailSampleDistance       "120.0"
        NavDetailSampleMaxError       "2.0"
        NavSmallAreaOnEdgeRemovalSize "81.0"
    }

    AnimationSystem
    {
        DisableServerInterpCompensation "1"
        DisableAnimationScript          "1"
        ServerPoseRecipeHistorySize     "60"
        ClientPoseRecipeHistorySize     "60"

    }

    ModelDoc
    {
        models_gamedata "models_gamedata.fgd"
        features        "modelconfig;gamepreview;wireframe_backfaces;distancefield"
    }


    Particles
    {
        //================= In Base Particles =================
        BindlessParticleShader               "1"
        EnableParticleShaderFeatureBranching "1"
        Features                             "non_homogenous_forward_layer_only"
        Float16HDRBackBuffer                 "1"
        PET_SupportFadingOpaqueModels        "1"

        // ================= Additional particle settings =================
        EnableMixedResolution         "1" // Mixed resolution request. Runtime support unverified.
        BindlessParticleShader        "1" //
        Budget_ActualTraces           "1" //
        Budget_RenderUS               "1" //
        Budget_SimulationUS           "1" //
        Budget_InterectionTests       "1" //
        MPropertyFlattenIntoParentRow "1" //
        ParticleTraceOffsetOnlyHit    "1" //
        ParticlesFoggedByDefault      "0" //
        PerVertexLighting             "0" //
        PostSimulate                  "0" //
        //GameSupportsLegacyShaders   "1" // Disabled. Upstream reports visual problems with some hero particles, unverified here.
        GPUParticles                  "1" //
        MixedResolution
        {
            Slices "16"
        }
    }

    Physics
    {
        EnableWorldCompounds "1"
    }

    ConVars
    {
        // -------- Performance Config! Sqooky's.gi / OptimizationLock -- ver. 4.2 -------- \\
        // The github is here https://github.com/Sqooky/OptimizationLock  \\


        // ================ Requests only. See docs/SETTING-REFERENCE.md for flags, scope and tests. ================
        // --- 0. IMPORTANT ---
        // citadel_in_world_item_panel_dpi              "0"     // default: "2"     | In-world texture resolution scale. Readability at zero untested.
        // mm_prefer_solo_only                          "true"  // default: "false" | Solo matchmaking preference when outside a party. No match guarantee.
        //citadel_per_weapon_per_surface_impact_effects "false" // default: "true"  | Likely per-weapon surface impacts. Tracer and ability effects unverified.
        //citadel_always_show_active_hud_stats          "true"  // default: "false" | Likely keeps active HUD stats visible.
        citadel_camera_use_vmdl_flatten_vertical        "true"  // default: "true"  | Zero relative camera Z for motion comfort. Input latency unmeasured.
        citadel_portrait_world_renderer_off             "false" // default: "false" | Portrait renderer off switch is false. Menu coverage unverified.
        citadel_trooper_glow_disabled                   "true"     // default: "false"     | Requests no trooper glow. Both teams and all modes unverified.
        cl_phys_enabled                                 "true"  // default: "true"  | Requests physics simulation on.
        lb_enable_dynamic_lights                        "true"  // default: "1"     | Allows dynamic lights at the registered default. Gameinfo override prohibited.
        r_citadel_enable_pano_world_blur                "true"  // Absent from the captured ConVar dump. Shop blur and cost unverified.
        r_particle_explicit_fetch                       "false" // Absent from the captured ConVar dump. Particle fetch and orb visibility unverified.
        r_particle_max_size_cull                        "900"   // default: "1200"  | Larger systems skip culling if over the threshold on every axis. Net cost unmeasured.
        r_size_cull_threshold                           "0.9"   // default: "0.8"   | Screen-size percentage threshold for culling. Specific objects affected unknown.
        sc_screen_size_lod_scale_override               "0.55"  // default: "-1"    | Apparent screen-size LOD scale. Model detail and cost unverified.
        steam_inputhandler_enabled                      "false" // default: "true"  | Requests Steam Input off. Other input paths and performance untested.
        citadel_use_pvs_for_players                     "false"  // default: "false"  | Requests player PVS use off. Online visibility rules unverified.

        // --- Render Distance ---
        r_farz       "6800" // default: "-1"    | Far clip override. A local 6842 probe read 6800. Remote value unknown.
        r_mapextents "6800" // default: "16384" | Maximum map dimension used to determine far clip. Interaction with r_farz unverified.

        // --- Enemy Health Bar Minor Tweaks ---
        // citadel_unit_status_delta_decay_delay  "0"   // default: 0.3    | Likely delay before the health delta decays.
        // citadel_unit_status_delta_decay_rate   "10"  // default: 3      | Likely health delta decay rate.
        // citadel_unit_status_recent_damage_time "inf" // default: "0.25" | Recent damage display time by name. Acceptance of inf is unknown.

        // --- 1. Outlines ---
        citadel_boss_glow_disabled                  "1"    // default: "0"    | Requests no boss glow. Walker coverage unverified.
        citadel_damage_offscreen_indicator_disabled "true" // default: "true" | Requests no off-screen damage indicator. Portrait behavior unverified.
        citadel_unit_status_allies_see_thru_walls   "true" // default: "true" | Requests ally status through walls. Separate outline settings exist.

        // --- 2. Field of View ---
        // Owner target at slider 90 under an assumed 16:9 horizontal projection. Actual camera model unverified.
        r_aspectratio "2.54" // 1.778 x tan(target FOV/2) gives 2.54 for 110 degrees under that model. Verify in game.

        // --- 3. HUD ---
        // panorama_render_target_cache_max_size        "134217728" // default: "31457280" | Render target cache limit by name. Units and allocation unverified.
        panorama_min_comp_layer_cache_cost              "0"         // default: "4096"     | Apparent layer cache cost threshold. Cache coverage and VRAM impact unmeasured.
        citadel_damage_report_enable                    "1"         // default: "1"        | Requests the damage report.
        citadel_damage_text_batching_window_ability     "1000"      // Absent from the captured ConVar dump. Ability damage batching window and units unresolved.
        citadel_distance_mouse_move_for_minimap_drawing "1"         // Absent from the captured ConVar dump. Minimap drawing behavior unresolved.
        citadel_hideout_ball_show_juggle_count          "1"         // Absent from the captured ConVar dump. Juggle minigame still exists in captured data. Mapping unknown.
        citadel_hideout_ball_show_juggle_fx             "1"         // Absent from the captured ConVar dump. Mapping to the new juggle setting unknown.
        citadel_hud_objective_health_debug_show_midboss "false"     // default: "false"    | Gameinfo override prohibited. False matches the registered default.
        citadel_hud_objective_health_enabled            "2"         // default: "2"        | 0 off, 1 shrines/Patron/Midboss, 2 T1 and T2, 3 barracks.
        citadel_minimap_trooper_size                    "2"         // default: "3"        | Apparent trooper marker size. Units unknown.
        citadel_show_minimap_reveal_indicators          "true"      // Absent from the captured ConVar dump. Reveal indicator control unresolved.
        citadel_show_old_neutral_camp_icons             "false"     // Requests newer neutral camp icons.
        citadel_unit_status_old_update_rate             "15"        // Absent from the captured ConVar dump. Recognition and effect unresolved.
        citadel_unit_status_single_bar_mode             "false"     // Absent from the captured ConVar dump. Recognition and effect unresolved.
        citadel_unit_status_stamina_low_pips            "7"         // Absent from the captured ConVar dump. Recognition and effect unresolved.
        minimap_trooper_update_rate_hz                  "2"         // default: "5"        | Apparent trooper minimap update rate in Hz.
        panorama_comp_layer_lru_lifetime                "4"         // default: "1"        | Apparent cache lifetime. Units and reuse unknown.
        v8_maximum_heap_size_mb                         "1024"      // V8 heap limit in MB. Actual usage and stutter impact unmeasured.
        citadel_unit_status_hide_names                  "true"      // default: "false"    | Requests hidden names on health bars. Check alongside the Interface menu.

        // --- 3.1 Enemy health numbers and damage numbers (owner settings, 2026-10-27) ---
        citadel_unit_status_max_distance_scale                 "1.3"  // Intended to scale distant health bars and numbers. Exact response unverified. [def: "1"]
        citadel_unit_status_offset_player_z_offset_adjustment  "48"   // Character Z adjustment intended to raise health bars and numbers. [def: "16"]
        citadel_damage_text_height_offset_near                 "134"  // Near height offset. Reduced from 150 to compensate for the higher bar. [def: "130"]
        citadel_damage_text_height_offset_far                  "214"  // Far height offset. Reduced from 230 to compensate for the higher bar. [def: "200"]
        citadel_damage_text_new_bullet_offset_x                "45"   // Intended to move bullet numbers right. [def: "30"]
        citadel_damage_text_new_ability_offset_x               "35"   // Intended to move ability numbers right. [def: "20"]
        citadel_damage_text_new_melee_offset_x                 "35"   // Intended to move melee numbers right. [def: "20"]
        citadel_damage_text_new_pure_offset_x                  "40"   // Intended to move pure damage numbers right. [def: "25"]
        citadel_damage_text_dynamic_emphasis                   "false" // Requests no extra emphasis above the damage threshold. Exact size unverified. [def: "true"]
        citadel_damage_text_follow_healthbar_scale             "false" // Requests damage text independent of victim health bar scale. [def: "true"]

        // --- 4. Lighting & Shadows ---
        lb_enable_stationary_lights "false" // default: "1" | Stationary and mixed light switch. Gameinfo override prohibited.


        // --- 5. FPS Caps & Minimized Throttling ---
        engine_low_latency_sleep_after_client_tick "false" // default: "false" | False leaves the option to delay low-latency sleep until after client simulation off.
        panorama_max_fps                           "30"    // Absent from the captured ConVar dump. Menu frame limiting unresolved.
        panorama_max_overlay_fps                   "30"    // Absent from the captured ConVar dump. Overlay frame limiting unresolved.

        // --- 6. Camera Tweaks ---
        // citadel_camera_listening_offset          "-1"    // default: "0"    | Disabled example. The same value is active below.
        citadel_camera_soft_collision_angle         "75"    // default: "75"
        citadel_camera_use_vmdl_flatten_horizontal  "false" // default: "true" | Requests no camera X averaging. No measured input latency effect.
        citadel_camera_wobble_disable               "true"  // Requests camera wobble off. Trigger coverage unverified.
        citadel_melee_shake_amplitude               "0"     // default: 0.55   | Melee shake amplitude by name. Other sources of shake may remain.
        citadel_melee_shake_duration                "0"     // default: 0.1    | Melee shake duration by name. Units unverified.
        engine_accurate_input_processing_delta_time "true"  // default: false  | When true, elapsed time given to the input processing will be the time elapsed since the last input processing. This is only relevant when input is processed multiple times per frame ( i.e. multiple ticks per frame)
        r_citadel_clip_sphere_min_opacity           "0"     // default: 0.4    | Minimum clip sphere opacity by name. Blur effect unverified.

        // --- 7. Camera settings ---
        cam_idealdelta                          "0"
        cam_ideallag                            "0"
        citadel_camera_height                   "0"
        citadel_camera_height_ceiling_distance  "0" // Absent from the captured ConVar dump. Recognition and effect unresolved.
        citadel_camera_listening_offset         "-1"
        citadel_camera_pitch_default            "0"
        citadel_stuck_camera_trace_extra_length "0"
        citadel_tightcamera_alternative         "1"
        nav_edit_use_camera                     "0"

        // --- 8. Texture Quality ---
        r_texture_budget_threshold     "0.7" // default: 0.9   | Budget threshold for shrinking the texture pool. Numeric convention unverified.
        r_texture_budget_update_period "0.5" // default: "0.1" | Time (in seconds) between updating texture memory budget.
        r_texture_stream_mip_bias      "1"   // default: 0     | Texture streaming mip bias. Menu Med maps to 1. Startup precedence unknown.
        r_texturefilteringquality      "0"   // 0 bilinear, 1 trilinear, 2 through 5 anisotropic 2x through 16x.

        // ================ IMPORTANT ================
        thread_pool_option "4" // default: "-1" | Requests option 4. Help supplies no mapping to thread counts or scheduling modes.
        // Upstream observations about boot.vcfg follow. Unverified on this build.
        // Upstream option 1 reportedly wrote efficiency.
        // Upstream option 3 reportedly wrote undifferentiated.
        // Upstream option 4 reportedly wrote auto_threads.
        // Upstream option 6 reportedly wrote max_threads.
        // Options 2, 5 and 7 through 10 reportedly cleared GlobalThreadPoolMode.
        // The presence of that string in engine2 does not verify the mapping.

        // Registered default is -1.
        // Upstream option -2 reportedly cleared the entry. Valid options are undocumented.


        // ================= UI ================
        //panorama_disable_box_shadow                 "true"  // default: "false" | Likely disables UI box shadows. Hitmarker and GPU effects untested.
        citadel_unit_status_healthbar_highlight_speed "999"   // default: "2"     | Requests a high highlight speed. Interpolation and accuracy unverified.
        closecaption                                  "false" // default: "false" | Requests closed captions off.
        panorama_allow_transitions                    "false" // default: "1"     | Requests Panorama transitions off. Other animations may remain.
        panorama_disable_blur                         "true"  // default: "false" | Requests Panorama blur off.
        panorama_panel_occlusion                      "true"  // default: "true"  | Requests panel occlusion. Rendering savings unmeasured.
        r_dashboard_render_quality                    "1"     // default: "1"     | Dashboard quality request. Preset files also set this name.

        // ================ Shadows ================
        lb_barnlight_shadowmap_scale             "0"    // default: "1"     | Barn light shadow map scale. Zero handling unverified.
        lb_csm_cascade_size_override             "1"    // default: "-1"    | Cascade width and height override. Units and handling of 1 unverified.
        lb_csm_draw_alpha_tested                 "0"    // default: "1"     | Requests no alpha-tested geometry in cascaded shadow maps.
        lb_csm_draw_translucent                  "0"    // default: "1"     | Requests no translucent geometry in cascaded shadow maps.
        lb_csm_override_staticgeo_cascades       "true" // default: "false" | Override Cascades that will render static objects with lb_csm_override_staticgeo_cascades_value.
        lb_csm_override_staticgeo_cascades_value "true" // default: -1      | Determines static geometry cascades with override enabled. Boolean spelling unverified.
        lb_dynamic_shadow_resolution_base        "16"   // default: "1024"  | Screen-sized light shadow resolution. 16 is outside 128 to 2048.
        lb_enable_shadow_casting                 "0"    // default: "1"     | Requests stationary and dynamic shadow casting off. Baked shadows have a separate switch.
        lb_ssss_samples                          "0"    // default: "11"    | Subsurface samples. 0 is outside 3 to 15.
        lb_sun_csm_size_cull_threshold_texels    "60"   // default: "10"    | Shadow map culling size in texels.
        r_citadel_shadow_caching                 "true" // default: "true"  | Requests shadow caching. Remaining shadow passes unverified.
        r_citadel_shadow_quality                 "0"    // default: 1       | Menu Low. Presets can also request shadow quality.
        r_size_cull_threshold_shadow             "2.4"  // default: "0.2"   | Shadow map size percentage threshold. Local 6842 readback was 2.4.
        sparseshadowtree_disable_for_viewmodel   "1"    // default: "1"     | Requests sparse shadow trees off for the viewmodel.
        sparseshadowtree_enable_rendering        "0"    // default: true    | Requests runtime sparse shadow trees off for static geometry.

        // ================ Lighting ================
        cl_retire_low_priority_lights               "1"    // default: "0"     | Allows replacement of low-priority dynamic lights by higher-priority ones.
        mat_async_shader_load                       "1"    // Absent from the captured ConVar dump. Recognition and effect unresolved.
        mat_max_lighting_complexity                 "0"    // default: "8"     | Apparent lighting complexity limit. Meaning of zero unknown.
        r_citadel_ssao_quality                      "0"    // default: "3"     | Menu Off. Other AO controls exist.
        r_citadel_ssao_thin_occluder_compensation   "0"    // Absent from the captured ConVar dump. Recognition and effect unresolved.
        r_citadel_sun_shadow_slope_scale_depth_bias "0"    // default: "3.54"  | \\
        r_distancefield_enable                      "1"    // default: "1"     | Requests distance field rendering.
        r_lightmap_bicubic_filtering                "1"    // Absent from the captured ConVar dump. Recognition and effect unresolved.
        r_lightmap_size                             "2048" // default: "65536" | Maximum lightmap resolution.
        r_lightmap_size_directional_irradiance      "0"    // default: "-1"    | Directional irradiance resolution. -1 inherits r_lightmap_size. Zero behavior unknown.
        r_multiscattering                           "1"    // Absent from the captured ConVar dump. Recognition and effect unresolved.
        r_rendersun                                 "0"    // default: "1"     | Requests sun lighting off.
        r_ssao                                      "0"    // default: "1"     | Requests screen-space ambient occlusion off.
        r_ssao_strength                             "0"    // default: "1.2"   | Apparent AO strength. Exact interaction with other AO settings unknown.

        // ================ Ragdolls ================
        cl_disable_ragdolls "0" // default: "0"  | Disable switch is off. Upstream reports an ability issue if enabled, unverified here.
        cl_ragdoll_limit    "0" // default: 20   | Maximum ragdolls shown. -1 removes the limit. Saved 20 prevailed on build 6842.

        // ================ Models ================
        cl_fasttempentcollision         "1000" // default: "5"  | Temporary entity collision setting. Scale and cost unknown.
        cloth_sim_on_tick               "0"    // default: "1"  | Requests tick-based cloth simulation off. Actual cadence unverified.
        enable_boneflex                 "0"    // default: "1"  | Requests bone flex off. Affected models unverified.
        ik_fabrik_align_chain           "1"    // default: "1"  | Requests FABRIK chain alignment on. Interaction with other IK settings untested.
        ik_final_fixup_enable           "0"    // default: "1"  | Requests final IK fixup off. Pose and cost effects unverified.
        props_break_max_pieces_perframe "0"    // default: "16" | Prop fragment limit per frame. -1 selects model default. Zero behavior unknown.

        // ================ Visual Clarity ================
        cl_show_splashes                     "0"     // default: "1"    | Requests splash display off. Exact effect coverage unknown.
        mat_colorcorrection                  "1"     // default: "1"    | Requests color correction on.
        r_character_decal_resolution         "4"     // default: "1024" | Character decal texture resolution. 4 is below the declared minimum 256.
        r_depth_of_field                     "0"     // default: "1"    | Menu depth of field toggle. Distinct from r_citadel_depthoffield_enable.
        r_effects_bloom                      "0"     // default: "1"    | Menu effects bloom toggle.
        r_post_bloom                         "0"     // default: false  | Menu post bloom toggle.
        sc_clutter_enable                    "false" // default: "true" | Requests scene clutter drawing off. Visibility and cost unmeasured.
        violence_ablood                      "0"     // default: "1"    | Requests alien blood off.
        violence_agibs                       "0"     // default: "1"    | Requests alien gibs off.
        violence_hblood                      "0"     // default: "1"    | Requests human blood off.
        violence_hgibs                       "0"     // default: "1"    | Requests human gibs off.
        volume_fog_intermediate_textures_hdr "false" // default: "true" | Apparent HDR switch for intermediate fog textures.
        // No demonstrated link to display HDR, bloom preference or performance.

        // ================ Network ================
        // Disabled examples. Check the active networking requests below the end banner.
        // cl_async_usercmd_send "true" // default: true    | Tail requests false. Send timing and prediction effects unverified.
        // cl_updaterate         "128"  // default: 20      | Requested updates per second. The tail requests 128. Server delivery unverified.
        // cl_interp             "0.01" // Console command to read effective interpolation time. No ConVar default.
        // cl_interp_ratio       "1"    // default: 2       | Ratio help gives ratio / updaterate. See cl_clock_buffer_ticks below before inferring timing.
        // cl_smoothtime         "0.01" // default: "0.2"   | Client prediction-error smoothing time in seconds.
        // cl_resend             "15"   // default: "0.5"   | Delay before retrying connect in seconds. 15 exceeds the declared maximum 2.

        // ================ System Related ================
        // Disabled hardware examples. No measured performance result.
        // battery_saver         "0"    // Absent from the captured ConVar dump. Recognition and effect unresolved.
        // cpu_level             "1"    // default: "2" | CPU level.
        // enable_priority_boost "true" // Console command. Help says disable for both enable and disable commands. Effect unresolved.
        // gpu_mem_level         "1"    // default: "2" | GPU Memory level.

        // ================ Particles ================
        // r_particle_mixed_resolution_viewstart "16"      // default: "500"   | Apparent mixed-resolution threshold. Visual effect unverified.
        //r_particle_timescale                   "1"       // default: "1"     | Time scale by name. Example matches the default. No evidence of faster simulation at 1.
        cl_aggregate_particles                   "true"    // default: "false" | Particle aggregation. Also requested in the tail.
        cl_particle_batch_mode                   "1"       // default: "1"     | Particle batching mode. Supported modes and per-hero effects unverified.
        cl_particle_fallback_base                "5"       // default: "0"     | Base for falling back to cheaper effects under load.
        cl_particle_fallback_multiplier          "10"      // default: "0"     | Multiplier for falling back to cheaper effects under load.
        cl_particle_sim_fallback_base_multiplier "100"     // default: "5"     | How aggressive the switch to fallbacks will be depending on how far over the cl_particle_sim_fallback_threshold_ms the sim time is.  Higher numbers are more aggressive.
        cl_particle_sim_fallback_threshold_ms    "1"       // default: "6"     | Amount of simulation time that can elapse before new systems start falling back to cheaper versions
        r_citadel_disable_particle_lights        "true"    // default: "false" | Requests particle lights off except for explicit renderer overrides.
        r_citadel_screenspace_particles_full_res "true"    // Absent from the captured ConVar dump. Recognition and effect unresolved.
        r_draw_particle_children_with_parents    "1"       // default: "-1"    | Requests drawing child particles with parents.
        r_limit_particle_job_duration            "true"    // default: "false" | Apparent job duration limit. No verified link to visual clutter.
        r_particle_allowprerender                "true"    // default: "true"  | Requests particle prerender support. Timing unverified.
        r_particle_batch_collections             "true"    // default: "false" | Requests particle collection batching. Also set in the tail.
        r_particle_fixedrandomseeds              "true"    // default: "false" | Fixed random seeds for debugging. Performance and specific visual effects unmeasured.
        r_particle_max_texture_layers            "4"       // default: "-1"    | Apparent particle texture layer limit. Minimum for correct visuals unverified.
        // r_particle_min_timestep                  "0.00241" // default: "0"     | Owner disabled after jagged fire and healing particles at 0.00241. More frequent simulation interpolates.
        r_particle_model_per_thread_count        "64"      // default: "32"    | Apparent particle model count per thread.
        r_particle_skip_postsim                  "true"    // default: "false" | Requests skipping post-simulation work by name. Scope unknown.
        r_physics_particle_op_spawn_scale        "0"       // default: "1"     | Physics particle spawn scale by name. Zero handling unverified.
        r_update_particles_on_render_only_frames "true"    // default: "false" | Requests particle updates on render-only frames. Cost unknown.
        r_world_wind_strength                    "0"       // default: "40"    | Requests zero world wind strength. Coverage unknown.

        // ================ Lod & Culling ================
        // sc_instanced_mesh_size_cull_bias     "10"    // default: "1.5"   | Bias for size culling of instanced meshes
        //mat_viewportscale                     "0.01"  // default: "1"     | Viewport scale. Example below the menu slider minimum 0.4. Saved precedence unverified.
        //sc_instanced_mesh_lod_bias            "0.001" // default: "1.25"  | Bias for LOD selection of instanced mesh
        //sc_instanced_mesh_lod_bias_shadow     "0.001" // default: "1.75"  | Bias for LOD selection of instanced meshes in shadowmaps
        sc_aggregate_bvh_threshold              "256"   // default: "128"   | Apparent aggregate BVH threshold. Units unknown.
        sc_allow_dithered_lod                   "false" // default: "true"  | Requests dithered LOD transitions off.
        sc_instanced_mesh_motion_vectors        "0"     // default: "1"     | Requests no motion vectors for instanced meshes.
        sc_instanced_mesh_size_cull_bias_shadow "10"    // default: "2"     | Bias for size culling instanced meshes in shadowmaps
        sc_layer_batch_threshold                "256"   // default: "128" | Apparent layer batching threshold. Units unknown.
        sc_layer_batch_threshold_fullsort       "120"   // default: "80"    | Tail also requests 20. Effective value unknown.

        // ================ Rendering Stuff ================
        // sc_aggregate_indirect_draw_compaction_threshold "1"     // default: "8"    | Indirect draw count threshold for compaction.
        //r_force_zprepass                                 "0"     // Absent from the captured ConVar dump. Recognition and effect unresolved.
        //sc_aggregate_render_mesh_shader                  "true"  // default: "true" | Mesh shader path where supported. Hardware use and cost unverified.
        //sc_aggregate_rtproxy_instanced_geo               "false" //
        //sc_aggregate_rtproxy_unique_geo                  "false" //
        citadel_video_preset                               "9"     // default: "3" | Outside the registered and menu range 0 to 3. Saved value and runtime handling unknown.
        r_citadel_gpu_culling                              "true"  // default: "true" | GPU culling. Gameinfo override prohibited.
        r_vma_defrag_algorithm                             "0"     // default: "1"    | 0 selects Fast. No verified benefit on the owner DX11 setup.
        rtx_dynamic_blas                                   "false" // default: "true" | Requests no dynamic BLAS creation for compute-skinned geometry. Ray tracing use unknown.
        rtx_dynamic_blas_caching                           "true"  // default: "true"
        rtx_force_default_hitgroup                         "true"  // default: "false"
        rtx_texture_resolution                             "64"    // default: 512
        sc_instanced_mesh_opaque_fade                      "false" // default: "true" | Requests opaque instanced mesh fading off.


        // ================ Sound ================
        snd_steamaudio_max_occlusion_samples "32"  // default: "64"   | Ray limit for volumetric occlusion.
        snd_steamaudio_num_diffuse_samples   "512" // default: "2048" | The number of directions considered for ray bounce by the game's audio


        // ================ Misc ================
        // Upstream experiments. Check the reference for evidence and open questions.
        //r_low_latency                                   "0"     // default: "1"     | Low latency mode. 0 off, 1 on, 2 NVIDIA on with boost. Owner uses Reflex On.
        //sc_force_materials_batchable                    "true"  // default: "false" | Material batching experiment. Semantics unverified.
        cc_captiontrace                                   "0"     // default: "1"     | Show missing closecaptions (0 = no, 1 = devconsole, 2 = show in hud)
        citadel_bullet_shot_offset_fade_time              "0"
        citadel_show_survey                               "true"
        citadel_test_ranked_summary                       "true" // Absent from the captured ConVar dump. Recognition and effect unresolved.
        cl_batch_entity_list_ops_during_latch             "true"  // default: "false" | Batch entity list adds / removes while latching interpolated variables to avoid mutex contention.
        cl_enable_eye_occlusion                           "false" // Absent from the captured ConVar dump. Recognition and effect unresolved.
        cl_generate_postdataupdatepreserved               "false" // default: "true"  | Requests no preserved callbacks for unchanged entities still in the PVS.
        cl_interp_parallel                                "true"  // default: "false" | Run interpolation in parallel for entities with no children.
        cl_phys_assume_fixed_tick_interval                "true"  // default: "true"  | Assume the client uses a fixed tickrate like the server (which may not always be true)
        csm_viewmodel_farz                                "1"     // Absent from the captured ConVar dump. Recognition and effect unresolved.
        csm_viewmodel_max_shadow_dist                     "1"     //
        csm_viewmodel_max_visible_dist                    "1"     //
        csm_viewmodel_nearz                               "512"   //
        debug_draw_enable                                 "true"  // default: "true"
        default_fov                                       "0"     //
        engine_max_ticks_to_simulate                      "2"     // default: "-1"    | Max number of ticks to simulate per frame, after which simulation will start to slow down compared to real time.
        r_async_compute_fog                               "true"  // Absent from the captured ConVar dump. Recognition and effect unresolved.
        r_citadel_depth_prepass_dynamic_objects           "false" // Absent from the captured ConVar dump. Recognition and effect unresolved.
        r_citadel_glow_health_bar_debug                   "false" // default: false   | Apparent health bar glow debug option. False matches default.
        r_citadel_gpu_preview_denoise_passes              "0"     // default: "3"
        r_drawropes                                       "false" // default: "true"
        r_drawtracers_firstperson                         "false" // default: "true"
        r_drawviewmodel                                   "false" // default: "true"
        r_enable_rigid_animation                          "false" // default: false
        r_hair_ao                                         "0"     // default: "1"     | Apparent hair ambient occlusion switch.
        r_max_portal_render_targets                       "2"     // default: 2       | Apparent portal render target limit. Mapping to visible doors unverified.
        r_particle_model_new                              "false" // default: "false" | Particle model switch. Current use unknown.
        r_particle_model_new8                             "false" // default: "true"  | Particle model switch. Current use unknown.
        r_particle_newinput                               "true"  //
        r_pixelvisibility_partial                         "false" // default: "true"  | Apparent partial pixel visibility switch. Algorithm and cost unknown.
        r_render_hair                                     "false" // default: "true"
        r_renderdoc_auto_shader_pdbs                      "false" // default: "true"  | Shader debug info on capture. False requests it off.
        r_skip_precache_validation_check                  "true"  // default: "false" | Requests skipping a precache validation check. Scope and risks unverified.
        r_strip_invisible_during_sceneobject_update       "1"     // default: "false" | Apparent invisible object filtering during scene update.
        sparseshadowtree_leaf_precision_viewmodel         "0"     // default: "0.0005"
        viewmodel_fov                                     "0"     // default: "54"

        // ================ Grass ================
        r_grass_end_fade   "0" // default: 3000  | Apparent grass fade end. Zero behavior unknown.
        r_grass_quality    "0" // default: "2"   | 0 off, 1 low, 2 medium, 3 high, 4 ultra.
        r_grass_start_fade "0" // default: 2000  | Apparent grass fade start. Zero behavior unknown.

        // ================ Dormant entities ================
        cl_simulate_dormant_entities "false" // default: "true" | Requests no simulation of dormant entities. Scope unknown.

        // ================ Audio ================
        audio_enable_spawn_mask_mix_layer        "false" // default: "true"  | Requests the map-load muting layer off.
        audio_enable_vmix_mastering              "false" // default: "true"  | Requests vmix mastering DSP off.
        audio_viewing_damage_decay_time          "0"     // default: 3
        audio_viewing_damage_hold_time           "0"     // default: "3"
        snd_boxverb_simd                         "true"  // default: "true"  | Requests SIMD for shoebox reverb. Matches registered default.
        snd_diffusor_simd                        "true"  // default: "false" | Requests SIMD for the diffusor. CPU and audio effects untested.
        snd_enable_subgraph_corenull_passthrough "false" // default: "true"  | Requests subgraph CoreNull passthrough off. Effect unverified.
        snd_mixahead                             "0.01"  // default: "0.001" | Mix-ahead request. Saved 0.001 prevailed against a different request (0.05) on build 6842.
        snd_soundmixer_version                   "2"     // default: "2"
        snd_steamaudio_num_threads               "4"     // default: 2       | Steam Audio real-time reflection thread count.
        snd_steamaudio_reverb_order_rendering    "0"     // default: 1       | Convolution reverb order. Order 0 uses one channel.
        snd_ui_positional                        "false" // default: false   | Tail also requests 1. Effective UI positioning unknown.

        // ================ Csm Shadows. ================
        // Cascade overrides below are untested. Zero and one need individual interpretation.
        // No controlled shadow quality or performance comparison.
        csm_cascade0_override_dist               "0"     // Cascade 0 distance override by name. Zero behavior unverified.
        csm_cascade1_override_dist               "0"     // Cascade 1 distance override by name. Zero behavior unverified.
        csm_cascade2_override_dist               "0"     // Cascade 2 distance override by name. Zero behavior unverified.
        csm_cascade3_override_dist               "0"     // Cascade 3 distance override by name. Zero behavior unverified.
        csm_max_dist_between_caster_and_receiver "0"     // Caster and receiver separation by name. Help calls this pushback.
        csm_max_num_cascades_override            "2"     // Number of sunlight shadow cascades.
        csm_max_visible_dist                     "0"     // Apparent maximum shadow visibility distance. Zero behavior unverified.
        csm_res_override_0                       "1"     // Cascade 0 resolution override by name. Handling of 1 unverified.
        csm_res_override_1                       "1"     // Cascade 1 resolution override by name. Handling of 1 unverified.
        csm_res_override_2                       "1"     // Cascade 2 resolution override by name. Handling of 1 unverified.
        csm_res_override_3                       "1"     // Cascade 3 resolution override by name. Handling of 1 unverified.
        csm_viewmodel_shadows                    "false" // Requests viewmodel shadows off.

        // ================ Disabled examples and upstream cautions (effects unverified) ================
        // citadel_hud_objective_health_idle_timeout         "0"       // Timeout before hiding objective health. Upstream reports Patron bar problems.
        // citadel_orb_debug_draw_state                      "-1"      // default: "-1"    | No assignment. Owner saw debug circles disappear after disabling the old request of 1.
        // lb_enable_baked_shadows                           "false"   // default: "1"     | Baked shadow switch. Gameinfo override prohibited.
        // phys_dynamic_scaling                              "false"   // Upstream reports holiday barrel problems. Cause unknown.
        // ai_disable                                        "1"       // Cheat command to idle NPCs. Separate from the ai_disabled ConVar below.
        // ai_disabled                                       "1"       // default: "0"
        // cam_idealdist                                     "0"
        // citadel_camera_dist                               "0"
        // citadel_camera_height_approach_speed              "0"       // Upstream reports a black screen at zero.
        // citadel_camera_hero_fov                           "106"     // default: "90"    | Example 106 exceeds the registered and menu range of 75 to 90 degrees.
        // citadel_crosshair_hit_marker_duration             "0.00001" // default: "0.1"   | Tiny positive hit marker duration. Visibility at this value unverified.
        // citadel_damage_text_show_effectiveness            "0"       // default: "0"     | Hero Testing binds Falloff Display to damage-number falloff.
        // citadel_first_person                              "true"    // First-person viewpoint. Upstream reports model issues.
        // citadel_roster_select_force_enable_priority_token "true"    // Upstream reports a crash. No verified cause.
        // citadel_rp_show_dev_messages                      "true"    // Apparent rich presence debug output.
        // citadel_weapon_spread_debug                       "true"    // Apparent weapon spread debugging.
        // cl_input_enable_raw_keyboard                      "1"       // default: "0"     | Raw keyboard input. Upstream reports held-key issues after Alt.
        // cl_particle_max_count                             "1500"    // default: "0"     | Apparent particle count limit. Upstream reports console warnings at low values.
        // cl_particle_sim_fallback_threshold_ms             "0.3"     // default: "6"     | Amount of simulation time that can elapse before new systems start falling back to cheaper versions
        // cl_phys_enabled                                   "false"   // default: "true"  | Disabled example. The active line requests physics on.
        // cl_skip_update_animations                         "true"    // Skip game animations. Upstream reports pose issues.
        // gpu_level                                         "1"       // GPU level. No verified forced value of 2.
        // instant_replay                                    "true"    // default: "true"  | Instant replay recording. Playback behavior unverified.
        // lb_enable_envmaps                                 "false"   // Environment maps. Gameinfo override prohibited.
        // movement_stats_debug_draw                         "true"    // Apparent movement debugging.
        // panorama_disable_descendant_filtering             "true"    // Disable descendant selector filtering. Upstream reports HUD issues.
        // panorama_disable_draw_fancy_quad                  "true"    // Upstream reports HUD issues.
        // panorama_enable_secondary_layout_pass             "false"   // Upstream reports text wrapping problems.
        // panorama_max_text_shadow_strength                 "10"      // Apparent maximum text shadow strength.
        // panorama_temp_comp_layer_min_dimension            "128"     // default: "512"   | Apparent temporary layer size threshold.
        // panorama_worldpanel_update_culling                "true"    // default: "false" | Upstream reports health bar issues. Update and distance behavior unknown.
        // phys_batch_ray_test                               "16"      // default: "0"     | Apparent physics ray test batching. Cost unknown.
        // r_citadel_gpu_culling_two_pass                    "false"   // default: "true"  | Two-pass GPU culling. Gameinfo override prohibited.
        // r_citadel_npr_force_solid_outline                 "false"   // Absent from the captured ConVar dump. Recognition and effect unresolved.
        // r_citadel_npr_outlines                            "false"   // default: "true"  | NPR outlines. Gameinfo override prohibited.
        // r_citadel_npr_outlines_max_dist                   "1"       // default: "1000"  | NPR outline distance. Gameinfo override prohibited.
        // r_citadel_selection_outline2_alpha                "0.2"     // default: "0.8"   | Selection outline alpha. Gameinfo override prohibited.
        // r_dopixelvisibility                               "0"       // Upstream reports invisible boxes.
        // r_draw3dskybox                                    "0"       // default: "1"     | Requests 3D skybox drawing off by name.
        // r_draw_first_tri_only                             "true"    // default: "false" | First triangle debug option by name. Renderer support unverified.
        // r_draw_instances                                  "0"       // Upstream reports box rendering problems on DX11.
        // r_draw_overlays                                   "0"       // Absent from the captured ConVar dump. Recognition and effect unresolved.
        // r_drawdecals                                      "1"       // default: "1"     | Draw decals. Upstream warns about lost ability indicators when off.
        // r_drawskybox                                      "true"    // default: "true"  | 2D skybox. Gameinfo override prohibited.
        // r_drawtracers                                     "0"       // Upstream reports missing ability indicators.
        // r_dx11_software_cmd_lists                         "0"       // DX11 software command lists. Upstream reports issues when disabled.
        // r_extra_render_frames                             "1"       // default: "0"     | Upstream reports latency at positive values and crashes at negatives. Unverified.
        // r_frame_sync_enable                               "false"   // default: "true"  | Upstream reports memory problems. Cause unknown.
        // r_opaque                                          "false"   // Absent from the captured ConVar dump. Recognition and effect unresolved.
        // r_showdebugoverlays                               "true"    // default: "false" | Requests debug overlays.
        // r_skinning_enabled                                "false"   // Upstream reports pose issues.
        // r_translucent                                     "false"   // Translucent geometry. Particle visibility may change.
        // r_wait_on_present                                 "true"    // Upstream reports lower frame rates. No timing data.
        // sc_aggregate_gpu_culling_show_culled              "true"    // default: "false" | Show GPU-culled aggregate meshes.
        // sc_aggregate_render_mesh_shader                   "false"   // default: "true"  | Selects the mesh shader path on supported hardware if enabled.
        // sc_aggregate_show_outside_vis                     "true"    // default: "false" | Upstream reports missing map geometry.
        // sc_disable_procedural_layer_rendering             "false"   // default: "false" | Gameinfo override prohibited. False matches default.
        // sc_skip_traversal                                 "true"    // default: "false" | Upstream reports a black screen.
        // sc_throw_away_all_layers                          "true"    // default: "false" | Upstream reports a black screen.
        // subtick_buttons_enabled                           "true"    // Upstream reports movement issues on Windows.
        // music_hideout_debug_enabled                       "true"    // Hideout music manager debugging.
        fog_enable                                           "false"
        volume_fog_enable_jitter                             "false"   // Requests volumetric fog jitter off. Runtime acceptance unknown.

        // ====================== Additional examples. Check flags for each name. ======================
        // skeleton_instance_lod_optimization      "false"  // default: "false" | LOD mask computation switch. Help describes forcing bone computation when enabled.
        // ragdoll_parallel_pose_control           "1"      // default: "0"     | Apparent parallel ragdoll pose control. No measured benefit.
        // r_light_flickering_enabled              "0"      // default: "1"     | Requests light flicker off by name.
        // r_decals                                "1"      // default: "2048"  | Apparent decal count limit. Coverage unknown.
        // r_decals_default_fade_duration          "1"      // default: "3"     | Apparent default decal fade duration. Units unknown.
        // particle_cluster_use_collision_hulls    "false"  // default: "true"  | Apparent particle cluster collision hull switch. Interactions unknown.
        // ent_joint_lines                         "false"  // default: "true"  | Joint-to-parent debug line.
        // ent_joint_names                         "false"  // default: "true"
        // disable_source_soundscape_trace         "true"   // default: "false" | Bypass individual soundscape lookups. The active tail requests 1.
        // animgraph_enable_parallel_op_evaluation "1"      // Absent from the captured ConVar dump. Recognition and effect unresolved.
        // animgraph_enable_parallel_preupdate     "1"      // Absent from the captured ConVar dump. Recognition and effect unresolved.
        // phys_threaded_cloth_bone_update         "1"      // default: "0"     | Apparent threaded cloth bone update.
        // phys_threaded_kinematic_bone_update     "1"      // default: "0"     | Apparent threaded kinematic bone update.
        // phys_threaded_transform_update          "1"      // default: "0"     | Apparent threaded transform update.
        // particle_cluster_nodraw                 "1"      // default: "0"     | Requests no particle cluster drawing by name. Affected effects unknown.
        // parallel_perform_invalidate_physics     "false"  // default: "false" | Apparent parallel physics invalidation. Tail requests 1.
        citadel_npc_force_animate_every_tick       "false"  // Absent from the captured ConVar dump. Recognition and effect unresolved.
        // citadel_perf_interval_report_s          "100000" // default: "60"    | The interval that we record performance stats to the log at measured in seconds
        // citadel_hideout_enable_testing_tools    "true"   // default: "false" | Apparent Hideout testing tools switch. Availability unknown.

        // ====================== Testing Version Commands ======================
        // r_fallback_texture_lod_scale "8" // Gameinfo override prohibited. Current enforcement untested.
        // r_propsmaxdist               "600"

        // ================ ai_ Commands ================
        // Check server authority and local behavior separately. No measured client gain.
        ai_async_queue_max_jobs                  "1"     //
        citadel_ai_path_pathing_time_ms_per_tick "20"    //
        ai_foot_sweep_enable                     "false" //
        ai_gather_conditions_async               "true"  //
        ai_lod_auto_enabled                      "true"  //
        ai_strong_optimizations_no_checkstand    "1"     //
        ai_think_interval                        "0.3"   //
        ai_think_interval_lod_low                "1"     //
        ai_think_interval_lod_med                "0.4"   //
        ai_think_interval_lod_very_low           "2"     //
        ai_use_async_ragdoll_fixup               "true"  //
        ai_motor_max_state_time_active           "0"     //

        // ================ citadel_ Commands ================
        citadel_action_refresh_interval        "0.11"  //
        citadel_damage_indicator_height        "10"    //
        citadel_damage_indicator_radius        "1"     //
        citadel_damage_indicator_width         "10"    //
        citadel_enable_new_ping_particle       "true"  // Absent from the captured ConVar dump. Recognition and effect unresolved.
        citadel_minimap_overlap_scan_distance  "0"     //
        citadel_player_outline_enemies         "false" // Gameinfo override prohibited. Current enforcement untested.
        citadel_portrait_unit_ag2_enable       "false" // Absent from the captured ConVar dump. Recognition and effect unresolved.

        // ================ cl_ Commands ================
        cl_bone_cache_optimization    "1"     //
        cl_phys_animated_hierarchy    "false" //
        cl_phys_networked_start_sleep "true"  //
        cl_phys_sleep_enable          "true"  //
        cl_ragdoll_default_scale      "0"     //

        // ================ lb_ Commands ================
        lb_allow_time_sliced_shadow_map_rendering              "false" // Absent from the captured ConVar dump. Recognition and effect unresolved.
        lb_bin_slices                                          "0"     //
        lb_csm_cross_fade_override                             "0"     //
        lb_csm_distance_fade_override                          "0"     //
        lb_csm_receiver_plane_depth_bias                       "0"     //
        lb_csm_receiver_plane_depth_bias_transmissive_backface "0"     //
        lb_cubemap_normalization_roughness_begin               "0.01"  //
        lb_dynamic_shadow_penumbra                             "false" //
        lb_dynamic_shadow_resolution_quantization              "8"     //
        lb_enable_fog_mixed_shadows                            "false" // Gameinfo override prohibited. Current enforcement untested.
        lb_enable_lights                                       "0"     // Gameinfo override prohibited. Current enforcement untested.
        lb_enable_newsum                                       "false" // Absent from the captured ConVar dump. Recognition and effect unresolved.
        lb_max_visible_barn_lights_override                    "1"     // Gameinfo override prohibited. Current enforcement untested.
        lb_mixed_shadows                                       "false" // Gameinfo override prohibited. Current enforcement untested.
        lb_precomputed_shadowmap_enable                        "false" //
        lb_shadow_map_cull_empty_mixed                         "true"  // Gameinfo override prohibited. Current enforcement untested.
        lb_shadow_texture_height_override                      "16"    //
        lb_shadow_texture_width_override                       "16"    //

        // ================ r_ Commands ================
        r_aoproxy_cull_dist                  "0.01"  // default: 12
        r_arealights                         "false" // Absent from the captured ConVar dump. Client still contains setting.r_arealights. Control unresolved.
        r_character_decal_monitor_render_res "64"    // default: 512
        r_citadel_depthoffield_enable        "false" // default: false | Gameinfo override prohibited. Current enforcement untested.
        r_citadel_fog_quality                "0"     // default: 1
        r_citadel_fsr_enable_mip_bias        "false" // default: true
        r_citadel_shadowdb                   "8"     // default: 2048
        r_citadel_ssao_denoise_passes        "0"     // Absent from the captured ConVar dump. Recognition and effect unresolved.
        r_citadel_ssao_radius                "0"     // Absent from the captured ConVar dump. Recognition and effect unresolved.
        r_enable_cubemap_fog                 "false" // default: true | Gameinfo override prohibited. Current enforcement untested.
        r_enable_gradient_fog                "false" // default: true | Gameinfo override prohibited. Current enforcement untested.
        r_enable_volume_fog                  "false" // default: true | Gameinfo override prohibited. Current enforcement untested.
        r_hair_indirect_transmittance        "false" // default: true
        r_hair_shadowtile                    "false" // default: true
        r_haircull_percent                   "100"   // default: -1
        r_impacts_alt_orientation            "false" // default: true
        r_late_particle_job_sync             "1"     // default: false
        r_monitor_3dskybox                   "0"     // default: true
        r_morphing_enabled                   "false" // default: true
        r_ropetranslucent                    "false" // default: true
        r_smooth_morph_normals               "false" // default: "true"
        r_ssao_blur                          "false" // default: "true"
        r_texture_budget_dynamic             "1"     // default: true
        r_texture_lod_scale                  "8"     // default: "1" | Gameinfo override prohibited. Owner read 1 locally on build 6842.
        r_texture_nonstreaming_load          "1"     // default: true
        r_texture_pool_reduce_rate           "512"   // default: 256
        r_texture_pool_size                  "6400"  // default: 1600
        // r_texture_stream_max_resolution      "128"   // default: 2147483647
        r_texture_stream_resolution_bias     "0.01"  // Absent from the captured ConVar dump. Recognition and effect unresolved.
        r_world_wind_frequency_grass         "0"     // default: 0.03
        r_world_wind_frequency_trees         "0"     // default: 0.003

        // ================ rope_ Commands ================
        // Rope controls. Which effects use them and at what cost is unknown.
        rope_collide              "0" //
        rope_smooth_enlarge       "0" //
        rope_smooth_maxalpha      "0" //
        rope_smooth_maxalphawidth "0" //
        rope_smooth_minalpha      "0" //
        rope_smooth_minwidth      "0" //
        rope_subdiv               "0" //
        rope_wind_dist            "0" //

        // ================ sc_ Commands ================
        sc_aggregate_gpu_vis_culling          "true"  // Absent from the captured ConVar dump. Recognition and effect unresolved.
        sc_cache_envmap_lpv_lookup            "true"  //
        sc_clutter_density_full_size          "0.5"   //
        sc_clutter_density_none_size          "1"     //
        sc_disable_spotlight_shadows          "1"     // Gameinfo override prohibited. Owner read false locally on build 6842.
        sc_dithered_lod_transition_amt        "0"     //
        sc_hdr_enabled_override               "0"     //
        sc_instanced_mesh_enable              "false" //
        sc_instanced_mesh_gpu_density_culling "false" //
        sc_max_framebuffer_copies_per_layer   "0"     //

        // ================ Misc Testing Commands ================
        r_citadel_shader_quality                     "0"     // default: 2   | Menu Shader detail Low. Med is 1 and High is 2. Startup precedence untested.
        animgraph_enable_dirty_netvar_optimization   "true"  //
        citadel_hud_unit_indicators_v2_show_distance "true"  //
        con_enable                                   "true"  //
        dsd_slow_cpu                                 "1"     // Absent from the captured ConVar dump. Recognition and effect unresolved.
        dsp_volume                                   "0"     //
        fx_drawmetalspark                            "false" //
        mat_tonemap_bloom_scale                      "0"     //
        minimap_update_rate_hz                       "10"    //
        nav_obstruction_async_update                 "true"  //
        panorama_transition_time_factor              "2"     //
        snd_steamaudio_ir_duration                   "1.0"   //
        snd_steamaudio_reverb_update_rate            "10"    //
        sparseshadowtree_disable_add_layers          "false" //
        sv_hide_ent_in_pvs                           "1"     //
        sv_remove_ent_from_pvs                       "1"     //
        tv_enable_delta_frames                       "false" //
        update_voices_low_priority                   "true"  //
        vis_sunlight_enable                          "false" //
        wind_system_default_resolution_xy            "0"     //
        wind_system_temporal_smoothing               "false" //


        // --------------------------------- END OF CONFIG OptimizationLock -- ver. 4.2 ------------------------------- \\


        rate
        {
            min     "133120"
            default "786432"
            max     "1000000"
        }

        // Networking - General
        sv_minrate                   "133120"
        sv_maxunlag                  "0.500"
        sv_maxunlag_player           "0.200"
        sv_lagcomp_filterbyviewangle "false"
        cl_usesocketsforloopback     "1"
        cl_poll_network_early        "0"
        cq_buffer_bloat_msecs_max    "120" // Command buffer limit in ms. Equivalent to 7.68 ticks only at 64 Hz.

        // Networking - Induced latency (pred offset)
        cl_tickpacket_recvmargin_desired              "5"     // Target command arrival margin in ms.
        cl_tickpacket_desired_queuelength             "1"
        cl_async_usercmd_send_disabled_recvmargin_min "0.5"   // Present in stock but absent from the captured dump. Meaning and effect unresolved.
        cl_clock_buffer_ticks                         "1"     // Extra clock margin in ticks. Help describes a replacement for cl_interp_ratio / cl_interp.
        cl_interp_ratio                               "0"
        cl_async_usercmd_send                         "false" // Stock requests false despite registered true. Prediction requirements unverified.

        // Nav gen
        nav_gen_connect_dist_a "2.0"

        // Stock comment describes class-change warnings. Name absent from captured dump.
        panorama_classes_perf_warning_threshold_ms "0.75" // Stock entry. Absent from the captured ConVar dump. Recognition and effect unresolved.

        // Panorama - enable minidumps on JS exceptions
        panorama_js_minidumps "1"
        // Stock request for render target caching.
        panorama_disable_render_target_cache "0"

        // Stock request for composition layer optimization.
        panorama_skip_composition_layer_content_paint "1"

        // Steam audio loading data
        snd_steamaudio_load_reverb_data     "0"
        snd_steamaudio_load_pathing_data    "0"
        snd_steamaudio_load_occlusion_data  "0"
        snd_steamaudio_load_dimensions_data "1"
        snd_steamaudio_load_materials_data  "0"

        // Steam Audio project specific convars
        snd_steamaudio_enable_custom_hrtf                                "0"
        snd_steamaudio_active_hrtf                                       "0"
        snd_steamaudio_pathing_order                                     "3"
        snd_steamaudio_pathing_order_rendering                           "3"
        snd_steamaudio_enable_pathing                                    "0"
        snd_steamaudio_enable_reverb                                     "0"
        snd_steamaudio_reverb_level_db                                   "-6"
        snd_steamaudio_enable_pathing                                    "0"
        snd_steamaudio_invalid_path_length                               "0.0"
        snd_steamaudio_max_probes_customdata_dimensions                  "100000"
        snd_steamaudio_dimensions_grid_height_max                        "100"
        snd_steamaudio_baked_dimensions_probelookup_usealternate         "1"
        snd_steamaudio_custombake_dimensions_size_and_inout_bake_enabled "1"
        snd_steamaudio_custombake_dimensions_outsidefield_bake_enabled   "0"
        snd_steamaudio_custombake_dimensions_smallsizefield_bake_enabled "0"
        snd_steamaudio_dimensions_max_ray_length                         "2500"
        cl_disconnect_soundevent                                         "citadel.convar.stop_all_game_layer_soundevents"
        snd_event_browser_default_stack                                  "citadel_default_3d" // Stock entry. Absent from the captured ConVar dump. Recognition and effect unresolved.

        // voip
        voice_in_process "1"

        // Sound debugging
        snd_report_audio_nan "1"

        // Audio system settings
        snd_sos_max_event_base_depth "10"
        sos_use_guid_filter          "1"

        voice_always_sample_mic
        {
            version "2"
            default "0"
        }

        reset_voice_on_input_stallout "0"
        voice_input_stallout          "0.5"

        audio_enclosure_calc_enabled "0"

        sc_layer_batch_threshold_fullsort "20" // Stock 20 conflicts with 120 above. Precedence unknown.

        // Perf/Parallelism
        iv_parallel_restore "1"

        // Stock requests bypassing individual source soundscape lookups. Cost unmeasured.
        disable_source_soundscape_trace "1"


        fps_max    "0" // Stock 400. Saved 1000 prevailed in the owner probe until +fps_max 0.
        fps_max_ui "0" // Stock 120. Owner uses +fps_max_ui 0 alongside the gameplay limit.

        in_button_double_press_window "0.3"

        // Convars that control spatialization of UI audio.
        snd_ui_positional            "1" // Stock 1 conflicts with false above. Precedence unknown.
        snd_ui_spatialization_spread "2.4"

        // sound volume rate change limiting
        snd_envelope_rate                        "100.0"
        snd_soundmixer_update_maximum_frame_rate "0"

        // Stock speaker bounds and default. The settings menu offers headphones and two speakers.
        speaker_config
        {
            min     "0"
            default "0"
            max     "2"
        }


        snd_soundmixer                   "Default_Mix"
        cloth_filter_transform_stateless "0"

        cl_joystick_enabled       "0"
        panorama_joystick_enabled "0"

        snd_event_browser_focus_events "true" // Stock entry. Absent from the captured ConVar dump. Recognition and effect unresolved.

        cl_max_particle_pvs_aabb_edge_length "100"

        // Particles
        cl_aggregate_particles       "true"
        r_particle_batch_collections "1"

        citadel_enable_vdata_sound_preload "true"

        r_add_views_in_pre_output "1"

        // Stock cubemap normalization maximum. Actual brightening behavior unverified.
        lb_cubemap_normalization_max "1"

        update_all_keyframed_in_spatial_partition_update               "0"
        parallel_update_surrounding_bounds_in_spatial_partition_update "1"
        always_perform_full_spatial_partition_update                   "1"
        cl_interp_parallel                                             "1"
        parallel_perform_invalidate_physics                            "1"
        phys_agg_world_compounds                                       "0"

        phys_cull_internal_mesh_contacts "1"
        cl_updaterate                "128"
        sv_parallel_checktransmit    "2"
        net_gather_child_fields_only "1"
    }

    Memory
    {
        EstimatedMaxCPUMemUsageMB "1"
        EstimatedMinGPUMemUsageMB "1"

        ShowInsufficientPageFileMessageBox      "1"
        ShowLowAvailableVirtualMemoryMessageBox "1"
    }
}
