---
name: patch-verify
description: Check for a Deadlock game update, repin the Valve data or compare both gameinfo.gi files with a supplied capture. Contacts Valve data only on request.
---

# Check or repin Valve data

**Input:** the owner's request for a status check or a repin. A hypothetical patch or supplied files stay offline, with gaps
named and simulated data never presented as a new build.

```sh
python3 utils/sync.py --valve                             # status check, only reports
python3 utils/reference.py --download utils/.cache/pins   # when it changed: the old files, before a repin moves the pins
python3 utils/sync.py --valve --record                    # repin, only when asked for one
```

`VALVE UNCHANGED` ends the task. For `VALVE CHANGED` run the comparisons of the
[refresh procedure](../../../docs/AFTER-GAME-UPDATE.md) on `utils/.cache/pins` and the printed candidate folder, then name what
changed for our settings. A status check stops there. A repin continues with the section on updating the record.

A name missing from a dump isn't proof of removal, and a matching PGI token doesn't certify matchmaking. The mirror may lag,
and the installed client may differ. Leave settings and the adopted upstream baseline alone.

**Files:** `sources.json`, `snapshot.json`, `coverage.json`, generated pages and `CHANGES.txt`. The review adds annotations,
AUDIT.md, CONFIGS.md and `known-findings.txt` where facts changed.

**Done:** `validate.py --source-dir` exits 0 with the new files, each new or resolved finding is explained by name, and both
config hashes are unchanged.

**PR:** the command prints the title and writes the body to `utils/.cache/sync-pr.md`. Add what the review found.
