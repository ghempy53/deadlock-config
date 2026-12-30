---
name: optimizationlock-diff
description: Compare OptimizationLock revisions and local Deadlock configs, recommend changes or apply only the requested upstream edits.
---

# Compare before adopting

Use [owner decisions](../../../docs/CONFIGS.md) and the [manifest](../../../docs/reference/sources.json).
`upstream_adopted_commit` identifies the adoption baseline. `upstream_commit` identifies the reference
comparison. Either may differ from both local files. Check actual Git history for partial or variant-specific
adoptions. Never use the last mention in the changelog as proof of adoption.

For upstream main run `python3 utils/sync.py`. It resolves the head, compares it with both pins, both configs and the
owner decisions, then prints a [verdict](../../../utils/README.md#upstream-check) with the next step. For supplied
files compare offline. For two other revisions use `--from OLD_SHA --to NEW_SHA` in place of the file pair.

```sh
python3 utils/upstream_diff.py --config both --old-file OLD_GI --new-file NEW_GI
python3 utils/compare.py stable-config/gameinfo.gi NEW_GI
python3 utils/compare.py experimental-config/gameinfo.gi NEW_GI
```

Review changed comments, README and commit context separately. Check each candidate against the pinned
Deadlock evidence. Include disabled settings, duplicate order and structural changes. Recommend adopt, skip
or defer with trade-offs. Preserve the owner's 2.54 request regardless of upstream's FOV table. A comparison
alone changes nothing.

For approved edits follow [gameinfo-setting](../gameinfo-setting/SKILL.md) and keep all other owner decisions.
Record the exact revision, variant, changes and exceptions. A check, rejected delta or isolated cherry-pick
must not advance the shared adoption baseline. Update it only when both files adopt a new baseline, then
follow the [refresh procedure](../../../docs/AFTER-GAME-UPDATE.md) for changed source metadata.
