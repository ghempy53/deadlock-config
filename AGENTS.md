# Deadlock gameinfo.gi

Work from the Git root. Inspect `git status --short --branch` and preserve local work. If available,
read `~/Projects/Deadlock-Modding/WORKFLOW.md` and use relevant shared skills. This project ships two
text configurations. Use its own evidence pins and checks. VPK builds and shared profile updates don't apply.
Keep work local unless asked to publish. Check Valve updates only on explicit request. Never schedule checks.

## Select the task

Use the relevant local workflow. Run commands from the Git root.
Compare stable and experimental offline with `python3 utils/compare.py`.

- [gameinfo-setting](.agents/skills/gameinfo-setting/SKILL.md) for a ConVar or engine key, a claim,
  an owner observation or a targeted tweak. Start offline with `python3 utils/reference.py --lookup NAME`.
- [gameinfo-update-audit](.agents/skills/gameinfo-update-audit/SKILL.md) for game updates, stock
  comparisons, source pins and reference refreshes.
- [optimizationlock-diff](.agents/skills/optimizationlock-diff/SKILL.md) for comparing upstream
  revisions or selectively adopting changes.

Research, comparison and review alone leave files unchanged. For a requested config edit default to
`experimental-config/gameinfo.gi`. Change stable only on explicit request. Preserve a supplied tested file
verbatim when asked to promote it. Never retune, normalize duplicates, restore engine sections, alter launch
options or adopt upstream changes as incidental cleanup.

[CONFIGS.md](docs/CONFIGS.md) records decisions and open tests. Respect uncapped DX11, Reflex On, texture choices,
Steam Input off, the 2.54 aspect request, HUD readability and particle decisions. Skip cap and scaling/DLSS
recommendations. Check relevant history and [owner reports](docs/research/) before inferring intent.
Distinguish registration, stock, upstream, each written file, owner observations and reproduced behavior.
Treat performance and precedence claims as unverified without supporting Deadlock evidence.

## Changes and handoff

Follow [editing and validation](docs/CLAUDE.md) for changes. Run `python3 utils/validate.py` offline
before and after config, tooling or reference edits. It exits 0 on clean main and names only new or resolved
findings. Fix a new finding, or accept one the requested change causes with `--update-baseline` and name it.
Use [utils/README.md](utils/README.md) for individual checks and source inputs. Codex must run checks
itself. The owner is an engineer. Skip basics, give a recommendation and report the actual diff,
tests, skips and remaining uncertainty. Never claim Windows or game tests from static results.
