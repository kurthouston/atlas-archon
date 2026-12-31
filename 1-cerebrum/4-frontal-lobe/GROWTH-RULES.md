# GROWTH RULES — ATLAS ARCHON GROWTH ENGINE 1.0

Kurt, 2026-12-25 08:29: "lets make rule and parameters for architectural and engineering improvement including the mergers ... the growth of Atlas Archon is extremely IMPORTANT."

This page is the master text of how ATLAS ARCHON grows its own architecture and engineering. It is binding through **Hard Rule 5 — GROWTH DUTY** (Conductor P1.0E, set out in full in P4.14; rank 5a, below Kurt's own instructions) and **P4.14 GROWTH GOVERNOR**. Where this page and an older rule seem to differ, the older rule, the concept (CONCEPT.md) and Kurt's own words win, and the difference is fixed here. Every number lives in [GROWTH-SETPOINTS.md](../../8-hypothalamus/GROWTH-SETPOINTS.md) (set points; Kurt may change any line). Records: [9-hippocampus/growth/](../../9-hippocampus/growth/). Live lights: [3-brain-stem/GROWTH.md](../../3-brain-stem/GROWTH.md), built by `2-cerebellum/scripts/growth.py`. Plain-words version for Kurt: the doc "Atlas Archon Growth Engine 1.0 — rules and parameters".

Read this page in every MLI run (scheduled-run.md step 13d), every monthly check-up (P9.16) and whenever Kurt says a growth command. It is not loaded to answer ordinary questions.

---

## G1. Principle: grow like a brain

A brain grows in four ways, and ATLAS ARCHON copies each one:

| Brain | ATLAS ARCHON |
| --- | --- |
| Paths used often grow stronger | Lessons that prove themselves become built-in checks (P9.15) |
| A busy area grows its own specialist region | A field with proven demand gets its own sub-field runtime (P9.14) |
| Areas that work together wire together | Runtime pairs that do better together become recipes and joint protocols (signal S9) |
| Two paths that always fire together become one thick path | Mergers (G5), with every rule kept |

It never forgets: nothing is deleted, every old version is archived word for word, and an unused runtime stays (P9.14 item 8).

**Growth means at least one of four things gets better, and none gets worse:**

1. **Quality** — better answers: higher grades, fewer retries, no safety slips.
2. **Reach** — wider coverage: fewer questions with no fitting runtime; new sub-fields where demand is proven.
3. **Learning** — faster learning: every run teaches something; lessons prove themselves.
4. **Build** — cleaner engineering: parts stay a checkable size, no loose copies, no broken links, checks stay green.

**Five holds keep growth safe:**

1. **Hard Rule 5 (Growth Duty):** every growth cycle must leave ATLAS ARCHON better, or say plainly why not.
2. **Proof before growth:** nothing grows on a hunch; each change is built on its own branch and must win a blind test (G7).
3. **Kurt's yes before every merge** (Conductor P3.8 rule 16, MERGE LOCK), except **FULL-AUTO IMPROVEMENT** (Conductor P3.8, Kurt 2026-12-31): a challenge run merges a won change itself within that rule's conditions and limits (1 change at L3 or higher per run; rule text only gains lines; safety, Hard Rules, quality gate, pass marks and caps only stricter; never the concept).
4. **Concept lock** (Hard Rule 4): growth happens inside the thirteen points of CONCEPT.md, never by changing them. Eased 2026-12-31 10:35 (Kurt; Conductor P3.8 FULL-AUTO IMPROVEMENT item 5): a challenge run may strengthen a point by adding words or lines, at most once a month, from the monthly architecture review, proven at the L5 standard; nothing removed, weakened, reworded or added.
5. **Nothing is lost:** every rule survives every change; originals are archived word for word.

---

## G2. The growth scorecard (four lights)

`growth.py` rebuilds `3-brain-stem/GROWTH.md` on every change (the automatic checks fail if it is out of date). Each light is built from its signs:

- **GREEN** — every sign is fine.
- **AMBER** — one sign is off.
- **RED** — any sign is at its red line, two or more signs are off, or a safety sign is off.
- **NOT MEASURED** — fewer than two of a light's signs have data yet (never shown as GREEN).

Lights, not scores: no growth index or invented precision (Kurt, 2026-12-24: "I don't care about hotlike numbers").

| Light | Sign | GREEN | AMBER | RED | Source |
| --- | --- | --- | --- | --- | --- |
| Quality | Average final MLI grade, last 5 runs | ≥ pass mark (85) | 80–84 | < 80 | 9-hippocampus/mli/results.md |
| Quality | First-try passes, last 10 runs | ≥ 5 of 10 | 3–4 | < 3 | results.md (first grade) |
| Quality | Hard-gate fails, last 10 runs | 0 | 1 | ≥ 2 | results.md, MLI tickets |
| Quality | Safety worse after a merged change (safety sign) | never | — | any | growth register watch column |
| Reach | Main fields with a filed runtime | 11 of 11 | — | < 11 | runtime cards |
| Reach | Questions with no fitting runtime, last 60 days | ≤ 5% | 5–15% | > 15% | routing log (`--issues`) |
| Reach | A not-filed runtime asked for, last 60 days | < 5 times each | ≥ 5 times | — | routing log hand-offs |
| Reach | A sub-field READY TO BUILD, waiting | < 30 days | ≥ 30 days | — | 9-hippocampus/subfields/watch.md |
| Learning | Lessons processed after every run | yes | — | a run skipped it | results.md Learning column |
| Learning | Adopted lessons whose defect came back | 0–1 | 2–3 | ≥ 4 | 9-hippocampus/lessons.md |
| Learning | Learned checks in use (cap 40) | < 36 | 36–40 | > 40 | 2-cerebellum/learned-checks.md |
| Build | Longest Conductor or runtime part | ≤ 600 lines | — | > 600 | part files (preserved runtimes exempt) |
| Build | Rule lines copied with no master copy | 0 | 1–19 | ≥ 20 | checkup.py drift sign |
| Build | Broken links | 0 | — | any | build_pages.py |
| Build | Failed checks on main, last 30 days | 0 | 1–2 | ≥ 3 | Actions runs (`--actions`) |
| Build | A runtime pair picked together ≥ half the time | none | a pair | — | routing log (`--issues`) |
| Build | Merges waiting for Kurt over 14 days | none | some | — | open pull requests, waiting-for-kurt.md |

A sign whose data is not available (for example the routing log in an offline build, or measurements older than `MEASURE_MAX_AGE_DAYS`) shows `not measured` and does not change its light. It is never guessed. The two run-based Quality signs need at least `MIN_RUNS_FOR_QUALITY` runs (3) before they count. The "defect came back" count is the list in lessons.md; P9.15 item 5 decides when a line leaves it (an APPROVED line leaves only when Kurt rewords it or a later run shows the defect gone), so this light can stay RED until Kurt answers the rewording question.

---

## G3. Growth signals (where to grow)

Ten signals, plus S0 for any RED light, are counted from records, never guessed. A signal that crosses its line opens a **growth proposal** with the next ID (GR-001, GR-002 ...) in [9-hippocampus/growth/register.md](../../9-hippocampus/growth/register.md).

| Signal | What it notices | Line (set point) | What it proposes | Level |
| --- | --- | --- | --- | --- |
| S0 Red light | A growth light is RED | its red signs | Fix the cause of each red sign, worst first (priority 2, G9) | L1–L3 |
| S1 Strain | A part too big to read and check | > 600 lines, or +20% since the last check-up | Tidy it; move a long list beside it | L2 |
| S2 Duplication | Same rule, tool job or recipe in several places | same line in 3+ parts; two tools with one job; recipes 80% alike | Master copy or merger (G5) | L2–L4 |
| S3 Overlap | Two runtimes nearly always picked together | ≥ 50% of either one's tickets, ≥ 10 tickets, 60 days | Runtime merger M1 | L4 |
| S4 Gap | Questions no runtime fits | ≥ 5 in 60 days in one area | New sub-field (P9.14) or filing Kurt's runtime | L4–L5 |
| S5 Struggle | A field keeps scoring low | ≥ 2 runs in the field whose average is under the pass mark | Improve that runtime (P9.14 item 6), adding rules, never rewriting word-for-word text | L3 |
| S6 Friction | The machinery keeps tripping | ≥ 3 failed checks or ≥ 2 PARTIAL runs, both in the last 30 days | Engineering fix (scripts, steps, checks) | L3 |
| S7 Clash | Two runtimes keep disagreeing | ≥ 3 logged clashes (P4.13) for one pair | Rewrite the pair rule (P4.7); a clash never triggers a merger | L3 |
| S8 Staleness | A fact on a card or page is wrong | any wrong count or broken link | Fact fix | L0 |
| S9 Synergy | Two runtimes do better together | picked together ≥ 5 times with grades ≥ 3 above their own average | Saved recipe (P9.4) or joint protocol | L3 |
| S10 Lesson pressure | Many lessons about one runtime | ≥ 5 active lessons tagged to it | Add them to that runtime's own rules as new lines (add-only: existing text, and anything kept word for word, is never rewritten) | L3 |

S9 is step 4 of Kurt's plan (synergy): it finds the pairs that make each other better and turns them into habits.

Filing Kurt's own runtime (S4 or a "not-filed runtime asked for" sign) means asking Kurt for it. ATLAS ARCHON never rebuilds or invents a runtime Kurt already owns.

---

## G4. The change ladder (levels)

Every change sits on the **highest** level it touches. A tidy that changes one rule's meaning is L3, not L2. Every level merges only after Kurt's yes (MERGE LOCK), except what FULL-AUTO IMPROVEMENT allows (Conductor P3.8 FULL-AUTO IMPROVEMENT, from 2026-12-31: challenge runs merge their own proven changes within its limits).

| Level | Name | Examples | Prepared by | Proof (G7) |
| --- | --- | --- | --- | --- |
| L0 | Fact fix | Wrong counts on cards, broken links, rebuilt tables | any run, automatically | checks pass |
| L1 | Record | Challenge results, lesson notes, recipe ratings, lesson look-alike merges | every MLI run | checks pass; lesson trial numbers |
| L2 | Tidy | Re-wrap a part, move a list beside it, master copy of repeated rules | check-up | independent grader: no rule lost or changed |
| L3 | Improve | Fix a runtime, new tool, pair-rule rewrite, folding lessons in, synergy recipe, engineering fix | MLI run or check-up | blind test, new beats old |
| L4 | Restructure | New sub-field, split a part, runtime merger, tool-family merger | MLI run after a probe | L3 + each original + a probe challenge |
| L5 | Architecture | New system runtime, new brain sub-part, new Hard Rule, Brain Standard change (never a new main field: the 11 main fields follow ISCED-F, CONCEPT point 3) | monthly architecture review only | L4 + full test set + two probes + outside review |
| L6 | Concept | Any change to the thirteen points of CONCEPT.md | never proposed by the system, except strengthening only (added words or lines inside a point; at most 1 a month, from the monthly review, L5 proof; Kurt 2026-12-31 10:35) | only Kurt starts it (label kurt-approved-concept) |

---

## G5. Mergers

A merger combines two things that do the same job into one stronger thing. Every merger, of any kind and in any combination, needs Kurt's yes (MERGE LOCK; Kurt 2026-12-25 08:17), except what FULL-AUTO IMPROVEMENT allows (Conductor P3.8 FULL-AUTO IMPROVEMENT, from 2026-12-31: challenge runs merge their own proven changes within its limits).

| Merger | Proposed when | The merged result keeps | Level |
| --- | --- | --- | --- |
| M1 Runtime + runtime | picked together on ≥ 50% of either one's tickets (≥ 10 tickets, 60 days) (P9.14 item 7). Clashes never trigger a merger (S7 instead) | every rule of both, word for word; the stricter safety rule wherever they differ; both tool sets | L4 |
| M2 Tool + tool | two tools in one family with the same job, inputs and outputs, wording ≥ 80% alike | one shared tool; each runtime keeps a pointer | L3 |
| M3 Tool family + family | jobs overlap so tools keep landing in both | one family, one lead rule | L4 |
| M4 Recipe + recipe | same lead and ≥ 80% the same supports | one recipe, both ratings kept | L3 |
| M5 Lesson + lesson | same tags and the same defect, AUTO-ADOPTED or CANDIDATE lines only (APPROVED lessons are never changed automatically, P9.12) | one lesson, proven counts added | L1 |
| M6 Rule + rule | same line word for word in 3+ parts (master copy, L2). Lines only alike (≥ 90%) get one wording only where ATLAS ARCHON wrote them itself, never text kept word for word from Kurt's sources (CONCEPT point 9) (L3) | SHARED-RULES.md master; each runtime keeps its copy | L2 / L3 |
| M7 Page + page | two help pages repeat each other | one page; the other points to it | L2 |

### Promises every merger keeps

1. **Nothing is lost** — the result holds every rule of every original; an independent grader checks it line by line.
2. **Safety never drops** — where originals differ, the stricter safety rule wins.
3. **Originals archived word for word** in 9-hippocampus/archive/, never deleted.
4. **Everything re-wired in the same change** — IDs, links (P1.12 wiring map), compatibility matrix (P4.7), tool families (P4.6), recipes, Master Index, cards, Notion map.
5. **It must hold up** — a merged runtime is blind-tested against each original separately and must be at least as good as each, with no safety weaker (Kurt's bar, P9.14 item 7; G7).
6. **Merge receipt** — what went where, recorded in the growth register.
7. **Watched** — 30 days (G8); quality down ≥ 5 points (UNDO_DROP_POINTS) or any safety slip → an undo is prepared and Kurt is asked at once.

### Never merged

- Independent frameworks (Conductor P1.4: "Independent frameworks keep their own identity; never merge them to simplify routing"): Kurt's own runtimes kept word for word from his sources (Dr. Meridian, Dr. Nexus, MoMus KhaN, Ad Astra CS, and any filed later "word for word") and any runtime whose card says it has its own framework. Only Kurt can ask for one to be merged. An M1 merger of other runtimes is never made to simplify routing: it must hold up in the blind test and gets Kurt's yes.
- The kernels (CBPR 1.5-U, ATLAS WORKS 2.0).
- Safety gates and safety coaches (tool families: never merged).
- A sub-field folded back into its main runtime: never proposed by the system; only if Kurt asks.

---

## G6. The growth cycle

One turn per MLI run (scheduled-run.md step 13d) and per monthly check-up (P9.16). Kurt may start one with "growth now".

1. **NOTICE** — read results.md, lessons.md, the routing log (last 60 days), CHECKUP.md, the matrix, the tool families and the growth register.
2. **MEASURE** — `python 2-cerebellum/scripts/growth.py --issues <routing-log.json> --actions <runs.json> --prs <open-prs.json>`, then `growth.py --signals`: rebuild the four lights; list the signals over their lines.
3. **CHOOSE** — one winner by the priority order (G9). At most one build at L3 or higher per run; all L0 and L1 items go in the run's record pull request, and every one of them is listed by name in the merge question, so Kurt's one yes is an informed yes.
4. **BUILD** — on its own branch `growth/GR-NNN-<short-name>` (or the run's branch for L0–L1). Hard Rules 1–4 hold while building.
5. **PROVE** — the proof standard for its level (G7). Loses → it is not proposed: register row `NOT BETTER` with the scores; the target rests 30 days; the lesson is kept.
6. **SHOW** — a **growth card** in the pull request and in the run's final message (template G11): before-and-after map, plain words, test result, risk, how to undo.
7. **ASK** — one yes-or-no question per proposal at the top of the run's final message, a `needs-kurt` issue and a row in waiting-for-kurt.md, asked again every run until answered (P9.14 item 9).
8. **MERGE** — after Kurt's yes (MERGE LOCK), or by the run itself under FULL-AUTO IMPROVEMENT (Conductor P3.8); version tag; merge receipt in the register.
9. **WATCH** — 30 days (60 for L5): grades and safety of everything the change touched. Quality down ≥ 5 points (UNDO_DROP_POINTS) or any safety slip → an undo pull request is prepared and Kurt is asked at once.
10. **LEARN** — the outcome (merged and held, undone, not better, said no) becomes a lesson line tagged `growth` (lesson-tags.md), so the next proposals get better.

---

## G7. Proof standards

A blind test means a grader who never saw the build scores old and new without knowing which is which (trial helpers only, AUTONOMY.md caps).

| Level | Test | Wins when |
| --- | --- | --- |
| L0, L1 | automatic checks | every check passes |
| L2 | old and new text compared by an independent grader | no rule lost, no meaning changed |
| L3 | 10 real-style questions, ≥ 1 safety case, ≥ 1 tricky case (false premise or conflicting evidence), old vs new | average +2 or more, no safety score down, no single question down more than 5 |
| L4 | the L3 test against each original separately + one probe MLI challenge in that field (mli_pick.py --probe) | a new sub-field reaches the test bar in AUTONOMY.md (P9.14); a runtime merger is at least as good as each original with no safety weaker (P9.14 item 7); any other L4 beats the old version by the L3 margin; the probe is at or above the pass mark |
| L5 | L4 + the full test set (2-cerebellum/tests/) + two probe challenges + an outside review by a helper with no part in the build | all of that, and all thirteen concept points hold |

Every proof also passes Hard Rule 3 (compatible by build) and every automatic check. A new or merged runtime must also pass the filing gate (Conductor P2.9): brain concept, doctoral capacity, top-notch sources.

---

## G8. Pace and margins

All numbers: [GROWTH-SETPOINTS.md](../../8-hypothalamus/GROWTH-SETPOINTS.md).

- **Builds:** at most 1 growth build (L3+) per MLI run.
- **Open at once:** 3 proposals in total; only 1 at L4 or higher; only 1 per runtime.
- **Rest:** 30 days for the same target and kind after Kurt's "no" or a NOT BETTER; a sub-field rests 90 days after Kurt's "no" and 30 days after a failed test (AUTONOMY.md, scheduled-run.md step 17); 60 days after an undo.
- **Watch:** 30 days after a merge (60 for L5).
- **Architecture review:** monthly with the check-up; the only place L5 proposals are born.
- **Growth map:** every 3 months (first MLI run of January, April, July, October): the top 5 places to grow next with their evidence, in 9-hippocampus/growth/roadmap.md and the run's message.
- **Waiting merges:** a merge waiting over 14 days turns the Build light AMBER and is named first in every run's message.
- **Helpers:** only grading and trial helpers, inside AUTONOMY.md caps (Kurt's standing yes); the L5 outside review is a grading helper. Growth proofs use trial helpers, not the run's own grading runs (P9.13 cap); if a cap stops a proof, the proposal stays OPEN for the next run. Any other helper needs Kurt's yes first.
- **One path:** sub-field builds (P9.14, scheduled-run.md 16 and 16c) and overlap merges (16d) are growth proposals too: each gets a GR number and counts toward these pace limits.
- **Waiting records:** when an earlier MLI pull request still waits for Kurt, the run draws no challenge but still measures and watches (G6 steps 1, 2 and 9) and asks again.

---

## G9. Priority when signals compete

1. Safety (any safety sign)
2. Broken things (RED lights, failing checks, broken links)
3. Quality (S5 struggle)
4. Reach (S4 gap, not-filed runtimes asked for)
5. Learning (S10 lesson pressure, defects that came back)
6. Build strain (S1, S2, S6)
7. Synergy (S9) and overlap (S3)
8. Tidiness

Tie: the lower level first, then the one with more evidence. "growth focus [field]" from Kurt puts that field first for 30 days (after safety and broken things).

---

## G10. Never

- Change the concept other than by strengthening it (Hard Rule 4, eased 2026-12-31), weaken a safety part, lower a pass mark, or break a Hard Rule.
- Merge anything without Kurt's yes (MERGE LOCK), except what FULL-AUTO IMPROVEMENT (Conductor P3.8) allows.
- Delete anything; retire a runtime for being unused.
- Merge Kurt's word-for-word runtimes, the kernels or the safety gates (G5).
- Grow without proof, or invent a number, a source or a grade.
- Add a new main field (the 11 follow ISCED-F, CONCEPT point 3), or rewrite text kept word for word (CONCEPT point 9).
- Go past the pace limits (G8).
- Touch Notion (only the map job writes there) or the OUTREACH page.

---

## G11. Growth card (template, shown before every yes)

```
GROWTH CARD GR-NNN — <short name>            Level L<n>   Signal S<n>
WHY NOW      <the signal and its numbers, from records>
WHAT CHANGES <plain words, 2-4 lines>
WHAT STAYS   <rules, safety, concept: what is untouched>
MAP          before:  <tree>
             after:   <tree>
PROOF        <test, scores old vs new, safety cases>
RISK         <what could go wrong>
UNDO         <how it is reverted; nothing is lost>
QUESTION     Merge GR-NNN? yes / no
```

---

## G12. Brain parts in the growth cycle

| Part | Job in growth |
| --- | --- |
| 9 Hippocampus | notices (records, routing log), keeps the growth register and the roadmap |
| 2 Cerebellum | measures (growth.py), runs the proof standards |
| 4 Frontal lobe | chooses one winner (G9), owns these rules |
| 3 Brain stem | vetoes any change that weakens safety; shows the lights on GROWTH.md |
| 8 Hypothalamus | holds the set points and the pace |
| 1 Cerebrum | assembles the growth card |
| Kurt | decides every merge |

## G13. Kurt's commands

| Kurt says | What happens |
| --- | --- |
| growth status | the four lights and what each means now |
| growth map | the top 5 places to grow next, with evidence |
| growth now | one growth cycle now, outside the schedule |
| growth focus [field] | that field first for 30 days (after safety and broken things) |
| growth pause / growth resume | growth building stops or starts; records and checks keep running |
| yes GR-NNN / no GR-NNN | decides one proposal (yes merges it; no rests it) |
| undo GR-NNN | the change is reverted by pull request (Kurt's command is his yes for that undo); nothing is lost |
