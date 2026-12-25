# Autonomy settings

This file switches ATLAS ARCHON's self-learning on and off (Conductor P2.8 and P9.12). Kurt can change any line at any time, or say "pause learning" in any chat.

| Setting | Value |
| --- | --- |
| MODE | AUTO |
| Merging | **Only with Kurt's yes, every time, any kind, any combination** (Kurt 2026-12-25 08:17; Conductor P3.8 MERGE LOCK). Nothing merges by itself |
| Shadow challenges graded | Skipped: Kurt switched to AUTO on 2026-12-24 13:48 ("have the 12:00am every day in full Auto"), before any shadow challenge |
| Grading helpers | Standing permission: GRANTED by Kurt in chat, 2026-12-24 12:58 Manila. Grading and trial helpers only, within the caps below. Kurt can withdraw it at any time |
| Pass mark, everyday answers and tests | 85 |
| Pass mark, health, legal and money answers | 90 |
| Pass mark ceiling | 92 |
| Retries, everyday answers | 1 |
| Retries, tests, challenges and high-stakes answers | 2 |
| Grading runs per day (cap) | 15 |
| Lesson trials per MLI run | ALL waiting candidates, every MLI run (Kurt, 2026-12-25 03:53: "I want all lesson to be processed every after MLI challenges"), after look-alikes are merged. One trial helper scores up to 40 blind pairs; more pairs, one more helper; each helper counts as 1 grading run. If the daily grading cap stops some, they are HELD in the priority order (Conductor P9.15 item 9) and go first next run |
| Active lessons (cap) | 30 |
| Lessons for expansion | FULL AUTO (Kurt, 2026-12-25 03:35: "make sure this can be perpetuated. I want it in full auto."): tags, proven counts, promotion to learned checks at proven 3, inheritance by every runtime, re-trial when a defect comes back, review every 30 days (Conductor P9.15). Prepared automatically; merged only after Kurt's yes (MERGE LOCK, 08:17). Listed in the weekly report; Kurt can undo any item |
| Learned checks (cap) | 40 |
| Nightly run and Sunday report | Done at the end of every MLI run (stage 6, 2026-12-24). No separate nightly task. Weekly report: first MLI run on a Sunday, or after 7 days without one |
| MLI runs per day (cap) | 3 (each uses 1 grade, up to 2 retries, and the trial helpers its candidates need) |
| Learn from every MLI run | Required (Kurt, 2026-12-25 02:25: "the system has to learn every challenge"). Every run ends with a learning result: ADOPTED, NO GAIN, HELD or NOTHING TO LEARN (scheduled-run.md step 12) |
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
| Overlap merge | Two runtimes picked together on 50% or more of either one's routing-log tickets over 60 days: build a merged runtime, test it blind, ask Kurt yes/no; originals archived (P9.14 item 7) Growth proposal M1 (GROWTH-RULES G5): counts toward the growth pace; never for independent frameworks (P1.4) |
| Monthly check-up | First MLI run of each month, or "check-up now" (Conductor P9.16). Facts fix themselves (counts, links); design changes wait for Kurt's yes; the locked concept never changes. HEALTH turns red after 45 days without one |
| Growth engine | Every MLI run measures the four growth lights and signals and may build ONE growth change (L3 or higher) on its own branch; fact fixes and records ride in the run's record pull request. Proof first (GROWTH-RULES G7); every merge waits for Kurt's yes (MERGE LOCK). Numbers: [GROWTH-SETPOINTS.md](GROWTH-SETPOINTS.md). Kurt: "growth pause" / "growth resume" (Hard Rule 5, Conductor P4.14) |
| Runtime retirement for non-use | Never (Kurt 2026-12-25 04:07) |
| Sub-field merge | Only after Kurt's yes (Conductor P9.14). Never automatic, in any mode |

**Modes:**

- **OFF:** every change waits for Kurt's yes, as before stage 5.
- **SHADOW:** answers are checked and retried; lesson decisions are worked out and reported, but nothing is adopted.
- **AUTO:** the system also works out, tests and prepares lesson and record changes itself, as pull requests with passing checks. **Every merge needs Kurt's yes** (Kurt 2026-12-25 08:17: "Merge applies to all in any combination. But strickly needs my permission."; Conductor P3.8 MERGE LOCK). Rules, runtimes, safety and kernels need Kurt's yes as before.
