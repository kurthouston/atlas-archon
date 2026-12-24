# MLI schedule

Kurt controls this by chat command (Conductor P9.13). Claude updates this page each time he does.

| Setting | Value |
| --- | --- |
| State | ON (runs every day until Kurt says "MLI stop" or "MLI pause") |
| When | Every day at 12:00 am (midnight), Manila time. The first run is the night of 2026-12-24 to 25 |
| Time zone | Asia/Manila |
| Scheduled task name | ATLAS MLI challenge run (approval setting: automatic) |
| Last change | 2026-12-24 13:44: Kurt said "schedule an MLI challenge every 12:00am my time until I stop it" |
| Runs per day (cap) | 3 (see AUTONOMY.md) |

**Commands:** "MLI schedule [when] [time]", "MLI pause", "MLI resume", "MLI stop", "MLI run now", "MLI status", "MLI history", "MLI report".

A scheduled run may start a few minutes before the set time, to avoid busy slots on the scheduler.
