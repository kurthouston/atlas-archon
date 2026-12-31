# MLI schedule

Kurt controls this by chat command (Conductor P9.13). Claude updates this page each time he does.

| Setting | Value |
| --- | --- |
| State | ON (Kurt, 2026-12-25 10:11: "MLI resume"); runs until Kurt says "MLI pause" or "MLI stop" |
| When | 3 times a month at 12:00 am (midnight), Manila time: on the 10th, the 20th and the last day of the month (Kurt 2026-12-31 21:46: "change the challenge schedule to 10th, 20th and last day of the month. So three times a month only in total."). The timer cannot say "last day", so it also starts on the 28th to the 31st and ends at once on a day that is not the last one. A run fewer than 3 days after the last one skips itself |
| Time zone | Asia/Manila |
| Scheduled task name | ATLAS MLI challenge run (approval setting: automatic) |
| Last change | 2026-12-31 21:46: Kurt set it to 3 times a month (next runs: Jan 10, 20 and 31, 2027). Before: 2026-12-31 10:26 every 5 days; 2026-12-25 10:11 resumed; every 2 days from 2026-12-24 13:54 |
| Runs per day (cap) | 3 (see AUTONOMY.md) |

**Commands:** "MLI schedule [when] [time]", "MLI pause", "MLI resume", "MLI stop", "MLI run now", "MLI status", "MLI history", "MLI report", "MLI auto-merge off", "MLI auto-merge on".

A scheduled run may start a few minutes before the set time, to avoid busy slots on the scheduler.
