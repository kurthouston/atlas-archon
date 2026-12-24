# Sub-fields: when ATLAS ARCHON grows a new one

Rule: Conductor P9.14 (Kurt, 2026-12-24). Numbers: [AUTONOMY.md](../../8-hypothalamus/AUTONOMY.md).

There are **two kinds, always kept apart** (separate tables, separate folders):

| Kind | What it is | Lives in |
| --- | --- | --- |
| Real-world sub-field | A field of study that really exists on the official list (ISCED-F 4-digit code), for example 0913 Nursing and midwifery | `1-cerebrum/runtimes/field/<main>/subfields/<name>/` |
| Discovered sub-field | A topic ATLAS ARCHON notices itself that is not on the official list, for example "drone crop spraying" | `1-cerebrum/runtimes/field/<main>/discovered/<name>/` |

A sub-field gets its own runtime, inside its main field runtime, only when its lights are all green:

| Light | It means | Real-world | Discovered |
| --- | --- | --- | --- |
| Demand | Enough real questions land there | ✓ | ✓ |
| Struggle | The main runtime does worse there | ✓ | ✓ |
| Own rules | Answers needed rules, tools or sources the main runtime lacks | ✓ | ✓ |
| Lasting | All three held two review periods in a row | ✓ | ✓ |
| Real | Independent sources show it exists in the world | (already official) | ✓ |

Then, in a scheduled run, ATLAS ARCHON **builds** it (nine brain parts), **tests** it blind against the main runtime, and **shows Kurt** an architecture map and a plain explanation, ending with one **yes or no** question. Nothing is merged without Kurt's yes.

| File | What it holds |
| --- | --- |
| [watch.md](watch.md) | The latest lights, one table per kind (written by `2-cerebellum/scripts/subfield_watch.py`) |
| [decisions.md](decisions.md) | Every proposal and Kurt's answer, one table per kind |
| [discovered-evidence.md](discovered-evidence.md) | Sources proving a discovered topic is real |
