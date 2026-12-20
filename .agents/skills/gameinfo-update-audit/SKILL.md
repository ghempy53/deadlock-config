---
name: gameinfo-update-audit
description: Assess Deadlock game updates against both gameinfo.gi files, compare stock or maintain source pins and generated references. Check live updates only when requested.
---

# Verify a capture

Separate comparison from refreshing the repository. For a hypothetical patch or supplied local evidence,
work offline. Read the [refresh procedure](../../../docs/AFTER-GAME-UPDATE.md) and
[manifest](../../../docs/reference/sources.json). Distinguish the prior pin, candidate capture and installed
client. Identify partial inputs and unknowns. Never present simulated data as a new build.

```sh
python3 utils/convars.py --config both diff --old-file OLD_DUMP --new-file NEW_DUMP
python3 utils/convars.py --config both --dump NEW_DUMP audit --pins
python3 utils/stock_diff.py --config both --stock NEW_STOCK
```

Compare against the same checks at the prior pin. Examine named changes to flags, defaults, help and bounds,
commands, menu and preset evidence, ordered mounts, empty and guarded sections, nested constraints and the
actual tail around `rate`. A matching PGI token can't certify matchmaking. Never infer removal from a dump miss.

For a requested live check, resolve full commits and record dates, hashes, `steam.inf` and primary Valve notes
separately from third-party captures. For a requested refresh, reconcile inputs and history before replacing
pins. Verify hashes, review the snapshot and durable annotations, regenerate and
[validate](../../../docs/CLAUDE.md). Report unsupported claims, inherited drift and outstanding runtime checks.
Leave settings and adoption history alone unless explicitly asked to change them.
