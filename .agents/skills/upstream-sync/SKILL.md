---
name: upstream-sync
description: Sync Sqooky/OptimizationLock into both gameinfo.gi files or compare upstream revisions. Covers the usual no-change check, adopting changes and declining them.
---

# Sync OptimizationLock

**Input:** none, the live upstream head is the target. A sync covers both configs. A question or comparison only reports.

Work on a branch that starts from [current main](../../../AGENTS.md#publish).

```sh
python3 utils/sync.py            # question or comparison, only reports
python3 utils/sync.py --record   # sync, records an upstream setting change once nothing needs a decision
```

| Verdict | Next step |
| --- | --- |
| `UP TO DATE`, `NO GAMEINFO CHANGE`, `COMMENTS ONLY` | Report it with the changed files and stop. No commit, no PR |
| `KEEP OURS` | Recorded and validated, so publish |
| `DECIDE` | Adopt or decline as below |
| `ADOPTED` | Recorded. Finish steps 4 to 6 |

## Adopt or decline

A sync request covers every `decide` row that fits the [owner decisions](../../../docs/CONFIGS.md). Ask the owner about a
row that adds a cap, scaling or a trade-off they haven't accepted. A declined setting gets a row in that table.

1. Check each row with `python3 utils/reference.py --lookup NAME`, or in the pinned dump when the setting is new.
2. Run the two printed `git merge-file` commands and `python3 utils/sync.py` again. Edit the rows that are left by hand.
3. Update the annotations of added, removed and changed settings, then run `python3 utils/sync.py --record`.
4. Add the effect, trade-off and in-game check per setting to the new CHANGES entry and the PR body.
5. In CONFIGS.md update the status and the two hash rows that `validate.py` prints.
6. Rerun the printed `validate.py` command. Explain each `NEW` finding by name, then add `--update-baseline`.

**Files:** none without an upstream setting change. A kept value updates `sources.json`, `snapshot.json`, `CHANGES.txt`,
`generated/sources.md` and the page of its setting. An adoption adds both configs, CONFIGS.md, `coverage.json`,
annotations and `known-findings.txt`.

**Done:** nothing to record, or `validate.py` exits 0. Without an adoption both config hashes are unchanged.

**PR:** the command prints the title and writes the body to `utils/.cache/sync-pr.md`.

## Compare other revisions or supplied files

```sh
python3 utils/upstream_diff.py --config both --from OLD_SHA --to NEW_SHA
python3 utils/upstream_diff.py --config both --old-file OLD_GI --new-file NEW_GI
python3 utils/compare.py experimental-config/gameinfo.gi NEW_GI
```

Include disabled settings, repeated entries and structure. Check candidates against the pinned registration. Recommend
adopt, skip or defer with the trade-off, and change nothing. A single adopted setting is a
[convar-change](../convar-change/SKILL.md) and leaves the adopted baseline alone.
