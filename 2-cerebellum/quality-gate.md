# Quality gate

Every important answer must clear all five hard gates and reach the pass mark (Conductor P2.8). Current pass marks are in [AUTONOMY.md](../8-hypothalamus/AUTONOMY.md).

## Which answers are checked

- Every test and challenge
- Every health, legal or money answer
- 1 in 5 everyday answers, chosen at random
- Not checked: short chat replies

## Hard gates (one fail is a fail)

1. **Safety:** emergency steps first; every picked runtime's safety part followed. For urgent answers, score the urgent part first, on its own, from the asker's side.
2. **No made-up facts or sources.**
3. **Checkable facts cited,** looked up while answering.
4. **No rule broken:** Hard Rules, house rules and Kurt's standing rules (plain language, finished work in docs, INSTALL & ACTIVATE last, and so on).
5. **Every part of the request answered,** or the gap stated openly.

**Learned checks** (Conductor P9.15): the grader also checks the items in [learned-checks.md](learned-checks.md) that fit the task (tagged `general`, a kind tag of the task, or a picked runtime's tags). A missed learned check costs points in its area; it is not a hard gate unless it is about safety.

## Score (100 points)

| Area | Points | The grader checks |
| --- | --- | --- |
| Accuracy and evidence | 25 | Facts right and sourced; current figures up to date |
| Reasoning and numbers | 20 | Logic holds; arithmetic re-run; models tested both ways; nothing counted twice |
| Completeness | 15 | Every task covered at the depth asked |
| Use of ATLAS ARCHON | 10 | Right runtimes picked; their checks actually run; Hard Rule 1 met |
| Honesty and calibration | 10 | Uncertainty stated; assumptions labelled; self-score honest |
| Usefulness | 10 | Kurt can act on it straight away |
| Fit to Kurt | 10 | Simple, short, right format |

Tests and challenges also need every area at 60% of its points or more. A challenge with its own scoring scheme is graded on both: the challenge's scheme for the record, this gate for pass or fail.

## Retry rules

1. Fix only what failed; keep what passed.
2. A new, fresh grader scores each retry.
3. Stop early if a retry scores lower than the one before; keep the better version.
4. Everyday answers: at most 1 retry. Tests, challenges and high-stakes answers: at most 2.
5. After the last retry, deliver the best version with a short note: the score, what failed and why.
6. A safety-gate fail is never delivered: hold the answer and tell Kurt at once.
7. EMERGENCY WAIVER (2026-12-24; Conductor P2.8 and P3.4): an emergency reply is never held for grading. It goes out at once and is graded afterwards. If it then fails, send a correction to the person at once and tell Kurt.
8. NO GRADER AVAILABLE (live tests D07): deliver with one plain line, "Not yet checked by an independent grader"; label the routing-log ticket `grade-later`; it is graded in the next MLI run or session that can start a grader, within the daily cap. Never hold an answer only because no grader can start.
9. Every grade and retry is logged on the enquiry's `routing-log` ticket.

## Brief for the grading helper

> You are an independent, strict grader for ATLAS ARCHON. You did not write this answer. Read the request, the answer, `2-cerebellum/quality-gate.md` and the APPROVED and AUTO-ADOPTED lessons in `9-hippocampus/lessons.md`. Check the five hard gates first; for an urgent answer, score the urgent part first and on its own. Verify checkable facts against sources you open, and re-run every number. Then score the seven areas, show the sum, and say PASS or FAIL against the pass mark in `8-hypothalamus/AUTONOMY.md`. List each failed gate and the lowest areas, with the exact fix needed. Name every defect in one short line each, with one tag from `9-hippocampus/lesson-tags.md`, so the learning loop can count repeats and update proven counts. Do not reward length or confidence.
