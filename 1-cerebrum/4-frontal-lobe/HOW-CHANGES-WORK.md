# How changes work

This GitHub repository holds the **master text** of ATLAS ARCHON, and since 2026-12-24 13:31 it is the only home. The old Notion pages are frozen: never edited.

## Changes to rules, runtimes, kernels, tables and pages

1. **Draft:** Claude makes the change on a new branch and opens a pull request (PR). Nothing official changes yet.
2. **Checks:** GitHub runs the automatic checks: all 9 parts present, INSTALL & ACTIVATE last, no lost rules, links between records work, readable tables and health page up to date, and **Hard Rule 3**: anything new must fit every other part (pair rules, common gate scale, tool families, recipe status, lessons marked "compat ok").
3. **Kurt's yes:** Kurt reads the short summary and says yes in the chat or in a GitHub comment. No yes, no merge, except a challenge run's own proven changes under full auto (see below).
4. **Merge:** Claude adds the change. It is now the master text, with full history.
5. **No Notion copy:** since the switch-over (2026-12-24 13:31), changes stay in GitHub only.
6. **The Notion map stays in step** (Kurt 2026-12-31 14:59: "I need the map in notion to be in full and auto update for any and all changes in atlas archon github"): the read-only map is rebuilt by itself after every merge and once a day. The automatic check "Notion map shows everything" fails when a file, runtime, tool, recipe or Conductor section would be missing from it.

## Written directly, no pull request

- **Routing log entries:** one GitHub Issue per enquiry, label `routing-log`.
- **Inbox:** new runtimes pasted through the "New runtime" form, label `inbox`. Filing one into the library is a change and needs a pull request.
- Recipe, tool and card updates are gathered into one pull request (at `/sleep`, or when Kurt asks).

## Self-learning (stage 5)

- **Shadow mode** (planned for the first 10 graded challenges: check and retry, adopt nothing) was skipped: Kurt switched to AUTO on 2026-12-24.
- In **auto mode**, it also works out and tests lessons and record updates itself, and opens them as pull requests. **Nothing merges without Kurt's yes**, of any kind, in any combination (Kurt 2026-12-25 08:17; Conductor P3.8 MERGE LOCK). Each one is listed in the Sunday report, where Kurt can undo it. A runtime fix, a new sub-field and a reworded approved lesson also wait for Kurt's yes ([waiting-for-kurt](../../9-hippocampus/waiting-for-kurt.md); Conductor P9.14 item 9).
- **Full auto from 2026-12-31** (Kurt: "I'm ok with B", "all parts of Atlas Archon as subject for improvement based on the challenges in full auto", "A."; Conductor P3.8 FULL-AUTO IMPROVEMENT): a challenge run now merges its own records, trial-won lessons, up to 3 reworded approved lessons (each must beat the old wording in a blind trial; the old line is kept), 1 part fix for any part of Atlas Archon and 1 bigger growth change per run, when every check passes. Rule text only gains lines; safety rules, Hard Rules, the quality gate, pass marks and caps can only get stricter; the 13 locked concept points can only be strengthened by themselves (added words or lines inside a point, at most once a month; Kurt 2026-12-31 10:35), never weakened. Every auto merge is listed, numbered, in the run's message, so Kurt can reply "undo 2"; a change that makes the next 2 runs worse is undone by itself. "MLI auto-merge off" turns it off. Everything else still waits for Kurt's yes.
- Settings and the stop switch: [AUTONOMY.md](../../8-hypothalamus/AUTONOMY.md). Rules: Conductor P2.8 and P9.12.

## Rules

- A new law or hotline in a rule needs its row in `1-cerebrum/5-parietal-lobe/facts/registry.csv`; otherwise the checks fail.
- Saved text that gives orders, hides characters or holds a secret needs Kurt's yes and the PR label `kurt-approved-text`; otherwise the checks fail.
- A removed or changed rule line needs Kurt's yes and the PR label `kurt-approved-removal`; otherwise the checks fail.
- With that yes, a rule may also be **joined** with a newer one (old wording kept word for word in the archive) or **moved** to a recall file (Conductor P1.13). Challenge runs can do neither by themselves: for them, rule text still only gains lines. Safety rules and Hard Rules never move out of the always-read parts.
- Nothing is ever deleted: old versions stay in the history, in tags and in `9-hippocampus/archive/`.
- Conductor rules: P1.8 (library map), P3.8 rule 16, P5.4, P9.3 and P9.6.

**The Notion map follows by itself** (Kurt, 2026-12-31 22:05): every change that lands on main updates the map, and the job says success only after it has read every page back from Notion. When a change replaces an older item in `9-hippocampus/WHATS-NEW.md`, start the older item with "OLD (now: ...)" or "PARTLY OLD (now: ...)". Before telling Kurt that the map is updated, check that the grey box on the live page names the newest commit.
