# MLI schedule

Kurt controls this by chat command (Conductor P9.13). Claude updates this page each time he does.

| Setting | Value |
| --- | --- |
| State | ON (Kurt, 2026-12-25 10:11: "MLI resume"); runs until Kurt says "MLI pause" or "MLI stop" |
| When | Every 5 days at 12:00 am (midnight), Manila time: on the 1st, 6th, 11th, 16th, 21st and 26th (Kurt 2026-12-31: "I need the challenges schedule changed to ones every 5 days"). The gap after the 26th is 6 days in a 31-day month and 3 days at the end of February; a run fewer than 3 days after the last one skips itself (so Mar 1 still runs after Feb 26) |
| Time zone | Asia/Manila |
| Scheduled task name | ATLAS MLI challenge run (approval setting: automatic) |
| Last change | 2026-12-31 10:26: Kurt set it to every 5 days (first run on the new schedule: Jan 6, 2027; the Jan 1 run skips itself, 1 day after the Dec 31 runs). Before: 2026-12-25 10:11 resumed; every 2 days from 2026-12-24 13:54 |
| Runs per day (cap) | 3 (see AUTONOMY.md) |

**Commands:** "MLI schedule [when] [time]", "MLI pause", "MLI resume", "MLI stop", "MLI run now", "MLI status", "MLI history", "MLI report", "MLI auto-merge off", "MLI auto-merge on".

A scheduled run may start a few minutes before the set time, to avoid busy slots on the scheduler.
