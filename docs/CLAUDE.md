# Repository maintenance guidance

Current as of the **2026-12-19 [config audit](AUDIT.md)**. Loaded by `.claude/CLAUDE.md`; applies to repository
maintenance regardless of assistant. The owner's current request overrides workflow suggestions here.

## Current files and owner decisions

- Stable and experimental have identical settings. Experimental corrects comments only.
  Both use OptimizationLock **4.2** (main `2358252`, synced December 16) plus
  the owner settings in [CONFIGS.md](CONFIGS.md), which is the current owner-decision, status and open-check record.
  Both intentionally retain upstream engine-section edits and duplicates.
- Valve data is pinned to build **6913** (GameTracking `f01138f`, repinned 2026-12-12). Both active files and all
  intentional disabled entries are covered in [SETTING-REFERENCE.md](SETTING-REFERENCE.md).
- Hardware/intent: Ryzen 7 9800X3D (SMT on, 16 logical processors), RTX 5070 12 GB, 1440p/270 Hz, **DX11**,
  Reflex On, uncapped FPS. CPU-bound fight lows are a working owner diagnosis; do not assert a measurement without a
  capture.
- Never recommend FPS caps or scaling/DLSS changes; those preferences are settled.
- Preserve on every upstream pull: `fps_max 0`, `fps_max_ui 0`, Steam Input off, mip bias 1, texture pool 6400,
  bilinear filtering, the disabled resolution-cap override, the disabled `r_particle_min_timestep` (owner fire-particle
  bisect, October 17), `r_aspectratio 2.54` (110 target under an unverified 16:9 model at slider 90, value = 1.778 x tan(FOV/2)),
  the section 3.1 HUD readability block (health-bar scale and height, damage-number offsets, emphasis and
  health-bar-scale following off) and the disabled soul-orb debug drawing (`citadel_orb_debug_draw_state`).
- Owner-tested November 3 on build 6842 ([runtime probe](research/OWNER-PROBE-2026-11-03.md)): five names matched values saved in
  `machine_convars.vcfg`. The owner reached zero on both frame limits using the launch options
  `+fps_max 0 +fps_max_ui 0`, now in the owner's launch line. Two `gameinfo_cannot_override` lines read Valve's
  defaults. Two control and two `cheat` values matched locally. Online values are untested.
- The owner reported a 90-degree hero-FOV cap in Sandbox (not reproduced); the 16:9 model behind 2.54 is an open
  question with a test in IN-GAME-SETTINGS. Inherited damage/HUD lines remain; do not say all damage-number settings
  are default. The owner accepts the inherited visibility and camera trade-offs (October 15).
- Experimental is the test bed: unless a request names stable, a config change targets
  `experimental-config/gameinfo.gi`. Change stable only when asked; take an owner-uploaded tested file verbatim.
- The owner is a professional engineer. Be direct, skip basics, and give a recommendation rather than a survey.
- Keep the repository current: the owner asked on 2026-12-07 to delete expired or invalid material rather than keep
  dated status notices. History lives in git and merged PRs; do not recreate archives or frozen copies unless asked.

## Scope

Preserve behavior unless the owner requests a behavior change. Documentation/audit work must not synchronize
upstream, delete questionable config entries, deduplicate, restore engine sections or retune settings just to pass
checks. Record proposed behavior changes with evidence and a test plan. Keep existing file style when a change is
authorized. No ASCII double quotes should be introduced inside prose comments; the repository's Mod Manager
compatibility check rejects odd quote counts per line.

Matching `PGIVersion` alone does not establish matchmaking compatibility. Both configs differ from stock in five
of the seven historically named guarded sections (Engine2 since 3.8). Neither file is a stock-section fallback.

## Research and claims

Pin one full GameTracking commit/build for dump, stock file and other captured Valve data. Identify SteamTracking
as a third-party mirror. Pin OptimizationLock independently for provenance. Use live sources when refreshing;
retain date, URLs and hashes. Read relevant merged PR bodies/diffs and the changelog before inferring intent.

- Missing from a dump means **unresolved**, not proven removed or ignored.
- `gameinfo_cannot_override` prohibits override by this file; it does not prove the feature itself is unavailable.
- `gamedll`, `clientdll`, `replicated`, `archive`, `cheat` and `developmentonly` are captured registration metadata.
  They are not a complete load-order or runtime acceptance specification. Never promise that gameinfo bypasses
  cheat/development restrictions, that the last duplicate wins, or that the menu always wins without evidence.
- Bounds are declared ranges. Check out-of-range values; do not claim observed clamping without a runtime test.
- Keep registered defaults, stock overrides, upstream values, written requests and measured values distinct.
- Inherited comments and configs establish intent/provenance, not performance improvements. Use explicit
  “original rationale not documented” / “effect unverified” when appropriate. Do not generalize other games.
- No in-game tests can be claimed from static review. State owner-reported results as such.

## Editing and validation

1. Establish baseline failures for both active configs before editing. Inspect `git status` and preserve unrelated work.
2. For authorized config changes, look up the setting against the pinned dump, inspect all occurrences and the
   current reference, then edit only the requested behavior. Append a dated `docs/CHANGES.txt` entry with evidence,
   written values and test status. `check.py --fix` only maintains line references.
   `check.py` validates each `line N  name` row against experimental, so keep the existing entry shape:
   ```
   SHORT TITLE IN CAPS (YYYY-MM-DD)
     line 603   name                                          "old"  ->  "new"
     Why: evidence and caveats. Untested in game: what the owner should check.
     Lines after N moved down by K.   (or: Line numbers unchanged.)
   ```
   Removed lines use `line --`. Stable-only edits get a `STABLE:` entry without `line N` rows and a `CONFIGS.md` update.
3. Run `python3 utils/check.py --config both`; optionally use `--strict-duplicates` to surface preserved duplicate
   policy findings. Run pinned `convars.py audit`, `stock_diff.py`, semantic comparisons and relevant tool tests.
   Report existing findings separately; zero syntax errors does not mean zero unresolved runtime issues.
4. Edit durable `docs/reference/*.json` annotations and regenerate with `python3 utils/reference.py`; run
   `python3 utils/reference.py --check`. Never edit generated references without fixing their generator/source.
5. Update current guidance and index as needed; replace or delete superseded statements instead of adding
   correction notices. Keep root README short. Show no behavioral change (config hashes) for documentation-only edits.
6. Keep installer Windows PowerShell 5.1 compatible and ASCII. Record lack of Windows execution when applicable.
7. Publish each change as its own focused PR into `main`; the owner tracks history through merged PRs. Use the
   branch prefix of the assistant's environment (for example `claude/` or `codex/`). If a branch's earlier PR is
   already merged, restart it from the latest `main`. Never overwrite another branch.

[AFTER-GAME-UPDATE.md](AFTER-GAME-UPDATE.md) contains the reproducible refresh process.
[utils/README.md](../utils/README.md) describes actual coverage and command syntax. Claude hooks run the syntax
checker after edits and at stop; they do not validate every external source, game behavior or installer execution.
