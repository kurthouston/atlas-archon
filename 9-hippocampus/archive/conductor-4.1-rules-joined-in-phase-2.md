# ARCHIVED: Conductor 4.1 wording joined in Phase 2 (2026-12-31)

Old wording that a newer rule had already replaced, kept word for word. Never routed. In Phase 2 of the improvement plan the old and the new line were joined, so each rule is said once. Text that only **moved** to `1-cerebrum/conductor/recall/` is not listed here: it is still live there, word for word.

## 1. Boot: the load map decides what else is opened

File: `1-cerebrum/conductor/part-1-cerebrum.txt`

Before:

```
2. Read this complete Conductor runtime: Parts 1 to 9, with its library
   map, command list and the Brain Standard file (P1.8, P1.10, P1.2A).
```

Now:

```
2. Read this complete Conductor runtime: Parts 1 to 9. Then open only
   what the load map lists for this job (P1.13).
```

## 2. Library map: opened when needed

File: `1-cerebrum/conductor/part-1-cerebrum.txt`

Before:

```
log, inbox, kernels, lessons, tests, archive, health, matrix, tool
families): 1-cerebrum/conductor/library-map.md, read at boot with this
part (P1.9).
```

Now:

```
log, inbox, kernels, lessons, tests, archive, health, matrix, tool
families): 1-cerebrum/conductor/library-map.md, opened when a file
must be found (P1.13).
```

## 3. Command list: opened when needed

File: `1-cerebrum/conductor/part-1-cerebrum.txt`

Before:

```
/map) is in 1-cerebrum/conductor/commands.md, read at boot with this
part (P1.9).
```

Now:

```
/map) is in 1-cerebrum/conductor/commands.md, opened when the user
types a command (P1.13).
```

## 4. Brain Standard file: opened when needed

File: `1-cerebrum/conductor/part-1-cerebrum.txt`

Before:

```
BRAIN definitions, word for word, are in 2-cerebellum/brain-standard/
BRAIN-STANDARD-2.0.txt (read with this part). RUNTIME jobs:
```

Now:

```
BRAIN definitions, word for word, are in 2-cerebellum/brain-standard/
BRAIN-STANDARD-2.0.txt (opened to build a runtime, P1.13). RUNTIME
jobs:
```

## 5. Notion switch-over is finished: one rule

File: `1-cerebrum/conductor/part-3-brain-stem.txt`

Before:

```
    Change it only through a pull request. Merge only after Kurt's yes
    and passing checks. Until the switch-over, copy the change to the
    Notion pages the same day; after it, Notion is a read-only backup.
    SWITCH-OVER DONE 2026-12-24 13:31 (Kurt): GitHub only. Never copy
    a change to Notion and never edit an ATLAS ARCHON Notion page
    (P1.8).
```

Now:

```
    Change it only through a pull request. Merge only after Kurt's yes
    and passing checks. GitHub only since 2026-12-24 13:31 (Kurt):
    never copy a change to Notion and never edit an ATLAS ARCHON Notion
    page (P1.8).
```

## 6. Undo rule: only the 5-point rule is live

File: `1-cerebrum/conductor/recall/r3-merging.txt`

Before:

```
    AUTO-UNDO: if the next 2 graded runs after an auto merge drop 3 or
    more points, or any safety score slips, the run reverts that merge
    by itself (a revert pull request, merged the same way) and tells
    Kurt.
```

Now:

```
    AUTO-UNDO: the run undoes a suspected change by itself (a revert
    pull request, merged the same way) and tells Kurt. When and what:
    AUTO-UNDO SCOPE below.
```

## 7. Undo rule: only the 5-point rule is live

File: `1-cerebrum/conductor/recall/r3-merging.txt`

Before:

```
    AUTO-UNDO SCOPE (debug, 2026-12-31; replaces the 3-point trigger
    above): AUTO-UNDO undoes only the suspected change (a lesson line,
```

Now:

```
    AUTO-UNDO SCOPE (2026-12-31):
    AUTO-UNDO undoes only the suspected change (a lesson line,
```

## 8. Concept changes: old and eased rule joined

File: `1-cerebrum/conductor/recall/r4-growth.txt`

Before:

```
  fix to L5 architecture (G4). L6 concept is never proposed by the
  system (Hard Rule 4).
  EASED 2026-12-31 10:35 (Kurt; P3.8 FULL-AUTO IMPROVEMENT item 5):
  the system may propose and merge an L6 change that only strengthens
  a concept point (added words or lines), at most one a month, from
  the monthly architecture review, proven at the L5 standard.
```

Now:

```
  fix to L5 architecture (G4). L6 concept (Kurt 2026-12-31 10:35; P3.8
  FULL-AUTO IMPROVEMENT item 5): the system may propose and merge only
  an L6 change that strengthens a concept point (added words or lines),
  at most one a month, from the monthly architecture review, proven at
  the L5 standard. Nothing else at L6.
```

## 9. Undo rule: only the 5-point rule is live

File: `1-cerebrum/conductor/recall/r4-growth.txt`

Before:

```
  30 days (60 for L5); undo prepared on a 3-point drop or any safety
  slip; architecture review monthly; growth map every 3 months (G8).
  UNDO DROP is 5 points since 2026-12-31, as in P3.8 AUTO-UNDO SCOPE.
```

Now:

```
  30 days (60 for L5); undo prepared on a 5-point drop or any safety
  slip, as in P3.8 AUTO-UNDO SCOPE; architecture review monthly;
  growth map every 3 months (G8).
```

## 10. Growth limits: old and eased rule joined

File: `1-cerebrum/conductor/recall/r4-growth.txt`

Before:

```
8 NEVER: change the concept, weaken safety, lower a pass mark, merge
  without Kurt's yes, delete, retire for non-use, grow without proof,
  or invent a number (G10).
  Item 8 yields to P3.8 FULL-AUTO IMPROVEMENT (Kurt 2026-12-31): the
  concept may be strengthened, and merges happen as that rule says.
```

Now:

```
8 NEVER: change the concept (P3.8 FULL-AUTO IMPROVEMENT may only
  strengthen it), weaken safety, lower a pass mark, merge outside P3.8
  without Kurt's yes, delete, retire for non-use, grow without proof,
  or invent a number (G10).
```

## 11. Notion switch-over is finished: one rule

File: `1-cerebrum/conductor/recall/r5-full-scan.txt`

Before:

```
DUPLICATE. GITHUB MASTER (P3.8 rule 16): the GitHub copy is the master
text. Until the switch-over, the Notion runtime page and its record
are backup copies kept word for word the same as GitHub. If they
differ, GitHub wins: report the difference to Kurt and fix the Notion
copies. Files and pages whose
title starts with ARCHIVED are never routed and never flagged as
DUPLICATE.
SWITCH-OVER DONE 2026-12-24 13:31 (Kurt): the Notion copies are
frozen; do not compare or fix them (P1.8).
```

Now:

```
DUPLICATE. GITHUB MASTER (P3.8 rule 16): the GitHub copy is the master
text. The old Notion copies are frozen since 2026-12-24 13:31 (Kurt);
do not compare or fix them (P1.8). Files and pages whose
title starts with ARCHIVED are never routed and never flagged as
DUPLICATE.
```

## 12. Notion switch-over is finished: one rule

File: `1-cerebrum/conductor/recall/r9-learning.txt`

Before:

```
Until the switch-over, also compare the GitHub master text (conductor,
runtimes and kernels folders) with the Notion pages; report any
difference (P5.4).
SWITCH-OVER DONE 2026-12-24 13:31 (Kurt): skip the Notion comparison;
GitHub is the only home (P1.8).
```

Now:

```
GitHub is the only home since 2026-12-24 13:31 (Kurt): nothing is
compared with Notion (P1.8).
```

## 13. Lesson trials: only the every-lesson rule is live

File: `1-cerebrum/conductor/recall/r9-learning.txt`

Before:

```
Trials: every waiting candidate, every MLI run (Kurt, 2026-12-25
03:53), each with 4 blind pairs (MLI 9.8); this replaces "at most 1
trial" above for MLI runs (P9.15 items 8 to 11).
```

Now:

```
Trials: every waiting candidate, every MLI run (Kurt, 2026-12-25
03:53), each with 4 blind pairs (MLI 9.8; P9.15 items 8 to 11).
```

## 14. Lesson trials: only the every-lesson rule is live

File: `1-cerebrum/conductor/recall/r9-learning.txt`

Before:

```
NIGHTLY: a scheduled run reads new tickets, finds candidates, runs at
most 1 trial, and in AUTO adopts or retires.
```

Now:

```
NIGHTLY: a scheduled run reads new tickets, finds candidates, runs
the trials (MLI RUNS below), and in AUTO adopts or retires.
```

## 15. Promotion: the fair-score rule of Phase 1 added here too

File: `1-cerebrum/conductor/recall/r9-learning.txt`

Before:

```
3 PROMOTE AT 3: a lesson at proven 3 becomes PROMOTED; its rule is
```

Now:

```
3 PROMOTE AT 3: a lesson at proven 3 whose score in lesson-scores.md
  is 0.6 or more (P2.10 item 4) becomes PROMOTED; its rule is
```

## 16. Waiting item: only the keep-running rule is live

File: `1-cerebrum/conductor/recall/r9-mli.txt`

Before:

```
results row, lessons. WAITING MERGE: while an earlier MLI pull request
waits for Kurt, a scheduled run draws no new challenge (the no-repeat
register must be merged first); it asks again and ends.
WAITING MERGE EASED (Kurt 2026-12-31): the run copies the waiting
run's register and results rows into its own records first, then
draws a new challenge as usual (scheduled-run.md step 0b).
```

Now:

```
results row, lessons. WAITING MERGE (Kurt 2026-12-31): while an earlier
MLI pull request waits for Kurt, the run copies the waiting run's
register and results rows into its own records first, then draws a new
challenge as usual (scheduled-run.md step 0b).
```

## 17. Lesson trials: only the every-lesson rule is live

File: `1-cerebrum/runtimes/system/mli/part-8-hypothalamus.txt`

Before:

```
- Lesson trials: at most 1 per day across all runs.
```

Now:

```
- Lesson trials: ALL waiting candidates, every run (AUTONOMY.md).
```
