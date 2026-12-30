---
name: game-result
description: Record what the owner saw or measured in game for a Deadlock setting. Documentation only, both configs stay as they are.
---

# Record an in-game result

**Input:** the setting and what the owner saw. Take date, build, installed file, renderer, menu value and session type from
the message. Write "not stated" for a missing one, and ask only if it would change the conclusion.

```sh
python3 utils/reference.py --lookup NAME   # names the annotation to edit
grep -rnw NAME docs/*.md docs/research
```

1. Annotation: add date, build and observation to `test_status`. Change `confidence` and `applicability` only as far as the
   result supports.
2. [CONFIGS.md](../../../docs/CONFIGS.md): update the decision row or status bullet. Remove or narrow the answered open check.
3. [IN-GAME-SETTINGS.md](../../../docs/IN-GAME-SETTINGS.md): only if the menu advice changes.
4. A session with several results also gets a note in `docs/research/`, linked from CONFIGS.md.

```sh
python3 utils/reference.py
python3 utils/validate.py
```

Record the observation apart from its cause. A visible change shows neither the loaded value nor what set it. Screenshots
may come from a modded client. A performance result needs repeated, comparable frame-time captures. If the result calls
for another value, propose it and leave the configs alone. No CHANGES entry, since no config changes.

**Files:** one annotation file, its generated page and CONFIGS.md, sometimes IN-GAME-SETTINGS.md.

**Done:** `validate.py` exits 0 and no document still lists the answered question as open.

**PR:** `Record owner result for NAME`

```markdown
Records the owner's result for `NAME`. Documentation only, no config change.

- **Observed:** DATE, build BUILD, FILE, RENDERER. WHAT THEY SAW
- **Shows:** WHAT IT SUPPORTS
- **Still open:** WHAT IT DOESN'T SETTLE

| Check | Result |
| --- | --- |
| `python3 utils/validate.py` | PASS (audits skipped) |
```
