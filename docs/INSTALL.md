# Install

Use [`DeadlockConfig-Update`](../README.md) for the current stable file (`-Ex` for experimental), or copy one by hand:

1. Close Deadlock. In Steam, use Deadlock → Properties → Installed Files → Browse, then open `game\citadel`.
2. Back up the existing `gameinfo.gi` outside that folder, with the game build and date in the filename. The update
   command does **not** make a backup.
3. Copy the desired `stable-config/gameinfo.gi` or `experimental-config/gameinfo.gi` over the installed file.
   They differ only in comments. See [CONFIGS.md](CONFIGS.md).
4. Restart Deadlock. Check for gameinfo/KeyValues parse errors and confirm the expected renderer, video settings,
   HUD and mods. A clean launch does not establish matchmaking compatibility or effective ConVar values.

**Undo:** close the game and restore a backup from the same game build, or use Steam → Properties → Installed Files →
*Verify integrity of game files* and check the resulting file against current stock. An old custom file may be incompatible with a
newer game build. Keep mods backed up separately; file verification is not a complete uninstall of extra mod files.

Game updates may replace `gameinfo.gi` or change what it accepts. Follow [AFTER-GAME-UPDATE.md](AFTER-GAME-UPDATE.md)
before reinstalling an old custom file. Both current configs contain inherited engine-section differences; neither
is certified as a stock-compatible fallback. See [TROUBLESHOOTING.md](TROUBLESHOOTING.md).

## Launch options and renderers

The owner's recorded test baseline is **Windows 11, DX11, Reflex On, uncapped FPS**, with an explicit DX11 launch
option retained by owner choice. Do not remove that option merely because a renderer is described as the default.
Record launch options with every comparison. Upstream launch-option lists are provenance, not evidence of benefit.

Keep `+fps_max 0 +fps_max_ui 0` in the owner’s launch options. In the 6842 Hideout probe without those options,
both limits matched the saved 1000. With the options they read 0 and the game saved 0
([owner probe](research/OWNER-PROBE-2026-11-03.md)). The owner’s recorded line is
`-dx11 -condebug -high -fullscreen -threads 16 +fps_max 0 +fps_max_ui 0`.

The files include some Vulkan-specific settings, but their presence does not verify Vulkan behavior. No
DX11/Vulkan comparison has been performed. Renderer-specific applicability and unknowns are recorded in the
[setting reference](SETTING-REFERENCE.md). Keep the owner's DX11 baseline for reproducing reported results.

## Where your video settings live

Both files retain stock `UserSettingsPathID "USRLOCAL"`; see the [engine-section reference](SETTING-REFERENCE.md).
Saved video settings are in `Steam\userdata\<account-id>\1422450\local\cfg\video.txt` (present on the owner's
install on 2026-11-03). Back it up with the config and record menu settings. Do not comment out
`UserSettingsPathID` as a tuning step.

The same folder holds `machine_convars.vcfg`, which held saved values for the frame limits and other archived names on this profile.
The owner's install had both files there on 2026-11-03. Five archived values matched the saved file on that profile.
Precedence for other names remains open. Edit it only with the game closed, and back it up first.
The order among `video.txt`, menu changes and the other layers still requires runtime observation.
