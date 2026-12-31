# COMMANDS (Conductor P1.10 command list)

Opened when a command is typed (Conductor P1.10, P1.13). Moved here from Part 1,
same meaning, in the 2026-12-25 tidy-up (Kurt's yes, check-up #94).

```
P1.10 COMMANDS (was C13)
/scan: full live scan; report NEW, CHANGED, MISSING, POSSIBLE,
  DUPLICATE, UNINDEXED, and anything you could not open; update the
  index if allowed.
/route [enquiry]: show chosen runtimes and tools with reasons; do NOT
  execute. /why: explain the latest routing decision.
/use [runtime]: honor the requested LEAD where valid; keep safety and
  dependencies; report incompatibilities.
/list: all runtimes by family and status, including discovered but
  unregistered ones. /tools [runtime]: list that runtime's tools.
/audit: check the whole library: gaps, overlaps, missing cards, broken
  links, index out of sync; plus the pattern report (P7.5).
/add: extract a runtime from the given source; build card and tools;
  keep the original intact; if it is not in nine parts, build its Brain
  Edition (Hard Rule 2, P1.0B).
/review [runtime]: show the full auto-built card; ask for approval; set
  the status the user picks; never set STABLE on your own.
/update [runtime]: keep the old version; create a separate version
  record in nine parts (Hard Rule 2); update the Master Index; record
  the changes. /retire [runtime]: set RETIRED; keep all history; exclude
  from normal routing.
/recipe save: evaluate the current combination; mark tested vs untested;
  ask for approval; only tested combinations may be Validated (Recipes
  are also saved automatically: P9.4).
/brain: one line for each of the nine parts and their sub-parts on the
  latest enquiry, from the shared workspace (P1.6A).
/sleep: run the sleep cycle now: replay the ROUTING LOG, lessons,
  re-rated recipes, pruning review and proposals (P9.10, P9.11); changes
  nothing without Kurt's yes. /map: show the wiring map and any broken
  or retired links (P1.12).
growth status: the four growth lights and what each means now
  (P4.14). growth map: the top 5 places to grow next, with evidence.
growth now: one growth cycle now (GROWTH-RULES G6). growth focus
  [field]: that field first for 30 days. growth pause / growth resume:
  growth building stops or starts; records and checks keep running.
yes GR-NNN / no GR-NNN: Kurt decides one growth proposal (yes merges
  it, MERGE LOCK; no rests it). undo GR-NNN: revert it by pull request
  (the command is Kurt's yes for that undo); nothing is lost.
MLI auto-merge off / MLI auto-merge on: challenge runs stop or start
  merging their own changes (P3.8 FULL-AUTO IMPROVEMENT; AUTONOMY.md).
  undo N: revert auto merge number N from a run's message.
```
