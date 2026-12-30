---
name: convar-change
description: Look up, assess or change a Deadlock ConVar or gameinfo.gi engine key, including performance claims. Edits only on request, experimental by default.
---

# Research or change one setting

**Input:** the setting, and the wanted value or the question. Change stable only if the owner names it.

```sh
python3 utils/reference.py --lookup NAME   # registration, both files, upstream, provenance and the annotation to edit
grep -nw NAME *-config/gameinfo.gi docs/CONFIGS.md docs/CHANGES.txt
```

Separate the registered default, bounds, flags and help from stock, upstream, our requests and observations. Read repeated
entries in order, including the stock tail. A disabled example is not a reset. `gameinfo_cannot_override` is a declared
restriction. Registration, order or equal values don't prove clamping, precedence or redundancy.

A name that the project lacks may still be registered as a ConVar or a command:

```sh
python3 utils/reference.py --download utils/.cache/pins
python3 utils/convars.py --dump utils/.cache/pins/convars.txt lookup NAME
grep -nw -A1 NAME utils/.cache/pins/commands.txt
```

For a runtime question match build, file, renderer, saved values, launch options, mods and session with the
[owner evidence](../../../docs/CONFIGS.md). A performance claim needs repeated, comparable frame-time captures. Answer with the
evidence, a recommendation and the smallest reversible check that separates the explanations. A question stops here.

## Change it

1. `python3 utils/validate.py` must pass first.
2. Edit only the requested line. Say why in its comment, without double quotes.
3. Add the [CHANGES entry](../../../docs/CLAUDE.md#record-an-authorized-edit). Update the annotation and, in CONFIGS.md, the
   decision row, the variant differences and the hash row that `validate.py` prints.
4. Regenerate and validate. An added or removed name needs `python3 utils/reference.py --refresh` instead of the first line.

```sh
python3 utils/reference.py
python3 utils/reference.py --download utils/.cache/pins
python3 utils/validate.py --source-dir utils/.cache/pins
```

Explain each `NEW` finding by name, then repeat the last command with `--update-baseline`.

**Files:** one config, CHANGES.txt, CONFIGS.md, one annotation file, `coverage.json` and a generated page. An added name
also changes `snapshot.json`, stable also `STABLE-NONDEFAULT-CONVARS.md`, a finding also `known-findings.txt`.

**Done:** `validate.py` exits 0, the config diff holds only the request, and the other config's hash is unchanged.

**PR:** `Set NAME to VALUE in experimental`

```markdown
Sets `NAME` from OLD to NEW in experimental. REASON

- **Evidence:** registered default, flags and help, or the owner's report
- **Trade-off:** WHAT GETS WORSE
- **Undo:** OLD LINE
- **Check in game:** WHAT TO LOOK FOR

| Check | Result |
| --- | --- |
| `python3 utils/validate.py --source-dir utils/.cache/pins` | PASS |
| Accepted findings | none, or each by name |
| Stable config | SHA-256 unchanged |

No Windows or in-game test.
```
