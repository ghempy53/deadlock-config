# Deadlock gameinfo.gi

Work from the Git root. Inspect `git status --short --branch` and preserve local work. If available,
read `~/Projects/Deadlock-Modding/WORKFLOW.md` and use relevant shared skills. This project ships two
text configurations. Use its own evidence pins and checks. VPK builds and shared profile updates don't apply.
Keep work local unless asked to publish. Check Valve updates only on explicit request. Never schedule checks.

## Select the task

Each recipe lists its input, exact commands, files touched, done criteria and PR body. Run commands from the Git root.
Compare stable and experimental offline with `python3 utils/compare.py`.

| Request | Recipe |
| --- | --- |
| Sync or compare OptimizationLock | [upstream-sync](.agents/skills/upstream-sync/SKILL.md) |
| Record an in-game result | [game-result](.agents/skills/game-result/SKILL.md) |
| Research or change a setting, assess a claim | [convar-change](.agents/skills/convar-change/SKILL.md) |
| Game update, Valve status check or repin | [patch-verify](.agents/skills/patch-verify/SKILL.md) |
| A PR was merged | Fast-forward the working branch as under [Publish](#publish), nothing else |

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

## Publish

Only when asked, on a branch that starts from current main. Leave merging to the owner.

```sh
git fetch origin main
git merge --ff-only origin/main   # or start a branch: git switch -c claude/TOPIC origin/main (codex/ for Codex)
git push -u origin HEAD
gh api repos/ghempy53/deadlock-config/pulls -f base=main -f head=BRANCH -f title='TITLE' -F body=@FILE --jq .html_url
```

After a merge the first three commands bring the working branch up to date.
