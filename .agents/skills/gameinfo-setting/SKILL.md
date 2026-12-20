---
name: gameinfo-setting
description: Research or change a Deadlock gameinfo.gi ConVar or engine key, assess a performance claim, or interpret owner tests. Only edit when requested.
---

# Investigate one setting

From the Git root, use the requested name or full path, for example

```sh
python3 utils/reference.py --lookup r_aspectratio
rg -n -w r_aspectratio stable-config/gameinfo.gi experimental-config/gameinfo.gi docs/CONFIGS.md
```

Read only the relevant entry, history and owner evidence. Check active, disabled and repeated occurrences in
order, including the tail. Distinguish a disabled example from a reset and nested constraints from direct
ConVars. For deeper evidence use the [manifest](../../../docs/reference/sources.json) and same-revision
inputs. With the pinned dump available use `python3 utils/convars.py --config both --dump FILE lookup NAME`.
A miss in the project subset says nothing about the full dump. Check command registrations separately.

Report the build and sources. Separate registered default, bounds, flags and help from stock assignments,
upstream, our requests and observations. A missing record leaves status open. Respect
`gameinfo_cannot_override` as a declared restriction. Don't infer clamping, precedence, restriction bypass or
redundancy from registration, order or equality. The owner's 2.54 aims for 110° under an unverified projection.

For runtime questions, match the build, file, renderer, saved values, launch options, mods and session
against [owner evidence](../../../docs/CONFIGS.md). Distinguish menu binding, readback, visible change and
cause. Treat screenshots as potentially modded. Require repeated comparable frame-time captures for performance
claims. Give the smallest reversible check that would separate plausible explanations and say when to stop.

For research, stop with the evidence and recommendation. For an authorized change follow the
[edit checklist](../../../docs/CLAUDE.md). Default to experimental only.
