# Autonomy settings

This file switches ATLAS ARCHON's self-learning on and off (Conductor P2.8 and P9.12). Kurt can change any line at any time, or say "pause learning" in any chat.

| Setting | Value |
| --- | --- |
| MODE | AUTO |
| Shadow challenges graded | Skipped: Kurt switched to AUTO on 2026-12-24 13:48 ("have the 12:00am every day in full Auto"), before any shadow challenge |
| Grading helpers | Standing permission: GRANTED by Kurt in chat, 2026-12-24 12:58 Manila. Grading and trial helpers only, within the caps below. Kurt can withdraw it at any time |
| Pass mark, everyday answers and tests | 85 |
| Pass mark, health, legal and money answers | 90 |
| Pass mark ceiling | 92 |
| Retries, everyday answers | 1 |
| Retries, tests, challenges and high-stakes answers | 2 |
| Grading runs per day (cap) | 15 |
| Lesson trials per night (cap) | 1 |
| Active lessons (cap) | 30 |
| Nightly run and Sunday report | Done at the end of every MLI run (stage 6, 2026-12-24). No separate nightly task. Weekly report: first MLI run on a Sunday, or after 7 days without one |
| MLI runs per day (cap) | 3 (each uses at most 3 grading runs) |
| MLI schedule | Set by Kurt's chat commands; see [9-hippocampus/mli/schedule.md](../9-hippocampus/mli/schedule.md) |

**Modes:**

- **OFF:** every change waits for Kurt's yes, as before stage 5.
- **SHADOW:** answers are checked and retried; lesson decisions are worked out and reported, but nothing is adopted.
- **AUTO:** the system also adopts and retires lessons and updates records itself, after tests pass. Rules, runtimes, safety and kernels still need Kurt's yes.
