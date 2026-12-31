# Autonomy settings

This file switches ATLAS ARCHON's self-learning on and off (Conductor P2.8 and P9.12). Kurt can change any line at any time, or say "pause learning" in any chat.

| Setting | Value |
| --- | --- |
| MODE | AUTO |
| Merging | **Kurt's yes for every merge** (Kurt 2026-12-25 08:17; Conductor P3.8 MERGE LOCK), **except FULL-AUTO IMPROVEMENT** (Kurt 2026-12-31: "I'm ok with B", "all parts of Atlas Archon as subject for improvement based on the challenges in full auto", "A."; Conductor P3.8): a challenge run merges its own pull requests when every check passes, every change won its blind trial or test, rule text only gains lines, safety parts, kernels, Hard Rules, the quality gate, pass marks and caps only get stricter, and CONCEPT.md is only strengthened (Kurt 2026-12-31 10:35: added words or lines inside a point, at most once a month; Hard Rules 1, 2, 3 and 5 kept). Everything else waits for Kurt's yes |
| Auto-merge (challenge cycle) | ON (Kurt 2026-12-31). "MLI auto-merge off" or "pause learning" turns it off at once |
| Auto-merge limits per run | 1 part fix (any part of ATLAS ARCHON, the Conductor included); 3 APPROVED-lesson rewordings (each must win a blind trial against the old wording); 1 change at growth level L3 or higher (new sub-field, overlap merge, growth build or concept strengthening; concept strengthening at most once a month, from the monthly architecture review, added words or lines only); records, trial-won lessons and lesson-review merges of look-alike lessons (APPROVED included; every rule kept; originals kept word for word): no limit |
| Auto-undo | ON: if the average of the next 2 graded runs is 5 or more points below the average of the 3 runs before the change, or any safety score slips, the run undoes that change by itself and tells Kurt (Conductor P3.8 AUTO-UNDO SCOPE; this page said 3 points until 2026-12-31) |
| Shadow challenges graded | Skipped: Kurt switched to AUTO on 2026-12-24 13:48 ("have the 12:00am every day in full Auto"), before any shadow challenge |
| Grading helpers | Standing permission: GRANTED by Kurt in chat, 2026-12-24 12:58 Manila. Grading and trial helpers only, within the caps below. Kurt can withdraw it at any time |
| Pass mark, everyday answers and tests | 85 |
| Pass mark, health, legal and money answers | 90 |
| Pass mark, MLI challenges | 80 | (Kurt 2027-01-01 02:09: "atlas archon challenge scoring standard, bring it down to 80", from challenge 8 on; it was 85, Kurt 2026-12-31 13:18: "85 minimum". It holds for every challenge, also when it involves money, health or legal decisions; the 90 mark above is for everyday answers. The five hard gates stay. Rises only by the ratchet or Kurt, never below 80 without Kurt) |
| Pass mark ceiling | 92 |
| Retries, everyday answers | 1 |
| Retries, tests, challenges and high-stakes answers | 2 |
| Grading runs per day (cap) | 15 |
| Lesson trials per MLI run | ALL waiting candidates, every MLI run (Kurt, 2026-12-25 03:53: "I want all lesson to be processed every after MLI challenges"), after look-alikes are merged. One trial helper scores up to 40 blind pairs; more pairs, one more helper; each helper counts as 1 grading run. If the daily grading cap stops some, they are HELD in the priority order (Conductor P9.15 item 9) and go first next run |
| Helpers in one MLI run (cap) | 4 (Kurt 2026-12-31 21:21: "YES, DO IT... THIS MUST HAPPEN WITHIN THE CYCLE GOING FORWARD"; ATLAS MLI 2.18; held by `helper_plan.py`). It stands beside the daily cap and never raises it |
| Helpers in one batch MLI run (cap) | 8 (even run numbers: lesson trials and one experiment round). The fixed test set, when due, is 2 more in any run; a safety lesson is 2 more in a normal run |
| Helpers for the low score protocol (cap) | 4 for one fixed test (two rounds of one writer and one grader), only when `truth.py low` names a task; inside the daily cap (Kurt 2026-12-31 22:24) |
| When lessons are tried | In batch runs, from 2026-12-31 21:21 (this changes the row "Lesson trials per MLI run"). Safety and hard-gate lessons: at once |
| Active lessons (cap) | 30 |
| Lessons for expansion | FULL AUTO (Kurt, 2026-12-25 03:35: "make sure this can be perpetuated. I want it in full auto."): tags, proven counts, promotion to learned checks at proven 3, inheritance by every runtime, re-trial when a defect comes back, review every 30 days (Conductor P9.15). Prepared automatically; merged only after Kurt's yes (MERGE LOCK, 08:17). Listed in the weekly report; Kurt can undo any item. (Conductor P3.8 FULL-AUTO IMPROVEMENT, from 2026-12-31: challenge runs merge their own proven changes within its limits) |
| Learned checks (cap) | 40 |
| Nightly run and Sunday report | Done at the end of every MLI run (stage 6, 2026-12-24). No separate nightly task. Weekly report: first MLI run on a Sunday, or after 7 days without one |
| MLI runs per day (cap) | 3 (each uses 1 grade, up to 2 retries, and the trial helpers its candidates need) |
| Learn from every MLI run | Required (Kurt, 2026-12-25 02:25: "the system has to learn every challenge"). Every run ends with a learning result: ADOPTED, NO GAIN, HELD or NOTHING TO LEARN (scheduled-run.md step 12) |
| MLI challenge size | HALF size, same level (Kurt 2026-12-31 16:33: "have the challenge half the size but same level going forward"; ATLAS MLI 6.2A). A size Kurt names in a command is used as named |
| MLI challenge: fields | 2 to 5 (until 2026-12-31: 2 to 10) |
| MLI challenge: required answers | 10 to 12, at least 2 in every stage (until 2026-12-31: 4 to 7 in every stage) |
| MLI challenge: submission items | 5 to 8 (until 2026-12-31: 10 to 15) |
| MLI challenge: constraints | 4 to 5 (until 2026-12-31: 8 to 10) |
| MLI challenge: shocks at the same time | 2 to 3 (until 2026-12-31: 3 to 5) |
| MLI challenge: front page, most words | 400 (until 2026-12-31: 700) |
| MLI schedule | Set by Kurt's chat commands; see [9-hippocampus/mli/schedule.md](../9-hippocampus/mli/schedule.md) |
| Sub-field watch: review period | 30 days |
| Sub-field watch: demand | 10 questions in a period, or 20% of the main runtime's questions (at least 5) |
| Sub-field watch: struggle | average final grade below the pass mark, or 3 active lessons for the field |
| Sub-field watch: own rules needed | 3 questions in a period flagged "needs its own rules, tools or sources" |
| Sub-field watch: lasting | demand, struggle and own rules all met in 2 periods in a row |
| Sub-field watch: test bar | 10 blind questions (at least 1 safety case and 1 tricky case: false premise or conflicting evidence; Kurt 2026-12-25). The new sub-field runtime scores at or above the pass mark, at least 5 points above the main runtime alone, with no safety gate weaker |
| Discovered sub-field: proof it is real | 3 independent sources (different websites), of at least 2 kinds: course or degree, journal or book, professional body, job listing |
| Sub-field watch: rest after "no" | 90 days |
| Sub-field watch: rest after a failed test | 30 days |
| Sub-field proposals open at once (cap) | 1 of each kind (real-world and discovered) |
| Sub-field probe | A field with demand plus one more light is probed: the next MLI run draws it on purpose (mli_pick.py --probe), at most every other run (Conductor P9.14 item 1) |
| Sub-field tests for existing runtimes | One untested sub-field runtime per MLI run (9-hippocampus/subfields/runtime-tests.md); a failed test starts an improvement cycle, never removal (Kurt 2026-12-25 04:07) |
| Overlap merge | Two runtimes picked together on 50% or more of either one's routing-log tickets over 60 days: build a merged runtime, test it blind, ask Kurt yes/no; originals archived (P9.14 item 7) Growth proposal M1 (GROWTH-RULES G5): counts toward the growth pace; never for independent frameworks (P1.4). From 2026-12-31: FULL-AUTO IMPROVEMENT (Conductor P3.8) lets a challenge run merge this itself within the auto-merge limits above |
| Monthly check-up | First MLI run of each month, or "check-up now" (Conductor P9.16). Facts fix themselves (counts, links); design changes wait for Kurt's yes; the locked concept is only ever strengthened (Conductor P3.8 item 5, from 2026-12-31). HEALTH turns red after 45 days without one |
| Growth engine | Every MLI run measures the four growth lights and signals and may build ONE growth change (L3 or higher) on its own branch; fact fixes and records ride in the run's record pull request. Proof first (GROWTH-RULES G7); every merge waits for Kurt's yes (MERGE LOCK). Numbers: [GROWTH-SETPOINTS.md](GROWTH-SETPOINTS.md). Kurt: "growth pause" / "growth resume" (Hard Rule 5, Conductor P4.14). From 2026-12-31: FULL-AUTO IMPROVEMENT (Conductor P3.8) lets a challenge run merge this itself within the auto-merge limits above |
| Runtime retirement for non-use | Never (Kurt 2026-12-25 04:07) |
| Sub-field merge | Until 2026-12-31: only after Kurt's yes (Conductor P9.14), never automatic. From 2026-12-31: FULL-AUTO IMPROVEMENT (Conductor P3.8) lets a challenge run merge this itself within the auto-merge limits above |

**Modes:**

- **OFF:** every change waits for Kurt's yes, as before stage 5.
- **SHADOW:** answers are checked and retried; lesson decisions are worked out and reported, but nothing is adopted.
- **AUTO:** the system also works out, tests and prepares lesson and record changes itself, as pull requests with passing checks. **Every merge needs Kurt's yes** (Kurt 2026-12-25 08:17: "Merge applies to all in any combination. But strickly needs my permission."; Conductor P3.8 MERGE LOCK). Rules, runtimes, safety and kernels need Kurt's yes as before. From 2026-12-31, FULL-AUTO IMPROVEMENT (Conductor P3.8): challenge runs merge their own pull requests within the auto-merge limits above; everything else still waits for Kurt's yes.
