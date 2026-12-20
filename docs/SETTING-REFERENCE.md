# Complete setting reference

Checked **2026-12-19** against captured Valve build **6913**, source revision **11337474** (GameTracking
`f01138f`), and OptimizationLock **4.2** (`2358252`). The pin is unchanged since the last check. Since build 6899 the stock file gained
`phys_cull_internal_mesh_contacts` (build 6905), which both configs now carry; `r_citadel_shader_quality` is new;
and four names both configs set are absent from the dump (`r_arealights`, the two hideout-ball juggle lines and
`citadel_show_minimap_reveal_indicators`), so their status is unresolved.
This covers both current configs: every scalar assignment, disabled tweak, repeated assignment, disabled command example, nested ConVar
metadata field and the empty render-pipeline alias section. Parent sections and locations are inventoried in
[coverage.json](reference/coverage.json).

## Browse by subsystem

| Reference | Contents |
| --- | --- |
| [Engine sections and content paths](reference/generated/engine.md) | Game metadata, mod mounts, engine sections, compiler/editor/audio tools and memory estimates |
| [Rendering, lighting and textures](reference/generated/rendering.md) | Rendering, light-binner, scene, material, fog, shadow and wind ConVars |
| [HUD, camera, input and menus](reference/generated/interface.md) | Citadel-specific settings, Panorama, input, frame limits and UI heap |
| [Audio and voice](reference/generated/audio.md) | Steam Audio, mixing, DSP, voice and microphone |
| [Simulation, particles and networking](reference/generated/simulation.md) | Animation, physics, particle jobs, AI, network and remaining ConVars |

Each page has a contents list and one entry per **full setting path**. Use browser find for the exact name.
Some prefixes span subsystems; each path still has one canonical entry. The
[stable non-default subset](STABLE-NONDEFAULT-CONVARS.md) is a quick diff, not the complete reference.

## Classification

The [audit](AUDIT.md) counts each **active path once per file**. The direct-name subset excludes nested
metadata, engine keys and disabled examples. [Coverage](reference/coverage.json) also labels every occurrence.

| Assessment | Evidence required |
| --- | --- |
| Confirmed effective | Current controlled observation isolating this file as the cause. None available. |
| Conditionally effective | The same active path occurs in stock, or a matching nondefault local value was reported in the 6842 probe. For ConVars this also requires current registration, no explicit block, no conflicting requests and no detected numeric range violation. |
| Blocked through gameinfo | The current registration explicitly carries `gameinfo_cannot_override`. This states a restriction. Enforcement on 6913 is untested. |
| Confirmed obsolete | Direct current evidence that a setting has been retired. None found. |
| Unresolved | The file route lacks the evidence above, a name is missing, a numeric request falls outside bounds, or requests conflict. |

Conditional evidence concerns the **path**, including a stock metadata field or tool option. It cannot establish
acceptance of a different value, a particular mod mount, execution on DX11, an online effect or a gain.
For example, stock uses `FileSystem/SearchPaths/Game` but does not supply the two custom paths.
The few positive local readbacks are historical. A menu binding alone cannot show gameinfo control.
Disabled lines make no request and appear separately. When a name occurs in both states, the path assessment
covers its active lines. The disabled examples keep their own flags, bounds and occurrence state.
The generator never promotes a setting to confirmed from a static comparison.

## Reading the fields

- **Stable / experimental:** all occurrences in file order, with line links and active/disabled state.
  These are written requests, not observed runtime values. A disabled line assigns nothing; it does not reset
  saved values, mods, server state or another active occurrence.
- **Valve registration default:** captured console default. A **stock gameinfo override** is a separate assignment
  in the shipped project file. Neither proves the live value.
- **Upstream:** OptimizationLock at the pinned commit. It establishes provenance and intended rationale, not
  effectiveness or a measured benefit.
- **Type / units / ranges:** the dump supplies flags and some bounds but no formal type field. Do not infer a
  boolean, clamp, units or sentinel from numeric spelling alone. Help and annotations state supported meanings;
  otherwise these are unknown. `rate/min`, `speaker_config/default` and similar paths describe a parent ConVar.
- **Flags:** client/server registration does not prove online execution. `replicated` makes server authority
  relevant. `archive` indicates persistence; saved values matched five local readbacks on one profile
  (owner-tested 2026-11-03, [runtime probe](research/OWNER-PROBE-2026-11-03.md)). `cheat` and
  `developmentonly` do not establish that gameinfo bypasses restrictions; two cheat lines matched locally,
  online untested. `gameinfo_cannot_override` identifies entries prohibited through this file; two tested lines read
  Valve's defaults.
- **Repeated values:** no engine winner is assumed. SearchPaths and RenderModes are repeated-key lists. A Python
  dictionary's last value is not evidence of Source 2 precedence.
- **Effectiveness:** matching stock/default may be a deliberate pin, not necessarily redundant when another
  layer exists. Absence from one dump does not prove removal. A binary string supports name recognition but
  does not establish its loader, valid values or performance effect.
- **Restart:** restart Deadlock for controlled gameinfo comparisons. Per-key hot-reload and restart requirements
  were not tested.

Other captured flags are preserved verbatim: `defensive`, `release`, `hidden`, `menubar_item`, `userinfo`,
`per_user`, `snapshot_ignored` and `demo`. Their names suggest protection, visibility, user state or recording
roles, but the inspected Deadlock sources do not specify all enforcement and lifecycle details. No performance
benefit or startup acceptance is inferred from them. A future source/runtime verification should refine these
unknowns without importing another game's flag semantics.

## Evidence strength

1. **Captured Valve data / documented behavior:** console help, stock assignments and presets at the pinned
   SteamTracking snapshot. SteamTracking is a **third-party mirror**, not Valve's publishing channel.
2. **Directly observed here:** parsed files, diffs, hashes, Git/merged-PR records and tooling results. No local
   Deadlock installation or live console was inspected.
3. **Owner-reported:** preferences, the October 17 particle bisect and the November 3 test and runtime probe,
   recorded in merged PRs and dated reports. They were not reproduced or measured here.
4. **Inference:** labelled interpretations of names/help, potential trade-offs and scope.
5. **Unknown:** unsupported keys, original rationale not documented, unresolved behavior or cost.

Stable preserves inherited comments, including stale claims. Experimental corrects comments only. This reference and
[current owner decisions](CONFIGS.md) supersede those claims as documentation.
CS2, Dota 2 and Source 1 behavior is not accepted as proof of Deadlock behavior.

## Sources and regeneration

- [Source manifest](reference/sources.json): full commits, build, URLs and SHA-256 hashes.
- [Pinned snapshot](reference/snapshot.json): relevant console metadata plus stock/upstream occurrences for offline regeneration.
- Durable annotations: [core](reference/core.json), [rendering](reference/rendering.json), [runtime](reference/runtime.json).
  They hold setting-specific explanations and the four matching nondefault `local_readback_6842` values.
  Earlier evidence links document original research. The registration, menu, stock and upstream rows use current pins. Flag, registration-scope, duplicate, disabled-state and restart caveats
  are generated from the snapshot, so they follow a refreshed dump; do not restate them in an annotation.
- [Coverage inventory](reference/coverage.json): every occurrence/section, exact config hashes and counts.

```sh
python3 utils/reference.py          # offline; uses durable annotations
python3 utils/reference.py --check  # missing/stale metadata or output fails
```

Do not hand-edit generated pages. Edit annotations, regenerate and inspect the diff. The explicit refresh is
hash-checked; follow [AFTER-GAME-UPDATE.md](AFTER-GAME-UPDATE.md). No generator changes a config.
