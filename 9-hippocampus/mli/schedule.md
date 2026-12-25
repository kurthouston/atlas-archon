# MLI schedule

Kurt controls this by chat command (Conductor P9.13). Claude updates this page each time he does.

| Setting | Value |
| --- | --- |
| State | PAUSED (Kurt, 2026-12-25 09:54: "first pause the MLI challenges schedule"); "MLI resume" turns it back on |
| When | Every 2 days at 12:00 am (midnight), Manila time: on odd dates (25, 27, 29, 31, then 1, 3, 5...). At the end of a 31-day month two runs fall one day apart (31st and 1st) |
| Time zone | Asia/Manila |
| Scheduled task name | ATLAS MLI challenge run (approval setting: automatic) |
| Last change | 2026-12-25 09:54: Kurt paused it (the scheduled task is turned off; no run on Dec 27). Before: 2026-12-24 13:54, once every 2 days |
| Runs per day (cap) | 3 (see AUTONOMY.md) |

**Commands:** "MLI schedule [when] [time]", "MLI pause", "MLI resume", "MLI stop", "MLI run now", "MLI status", "MLI history", "MLI report".

A scheduled run may start a few minutes before the set time, to avoid busy slots on the scheduler.
