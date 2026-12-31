# How to use ATLAS ARCHON

A library of runtimes (small brains) plus the Conductor (the big brain) that picks the right ones for each question. Same rules as before; this page is the short, current version. The old Notion-era page is kept in [notion-backup](../9-hippocampus/notion-backup/how-to-use-notion-era.md).

## Ask a question

1. In a chat with Claude, say *"Atlas Archon, [your question]"*.
2. Claude opens START HERE in GitHub, picks the runtimes and tools, answers, and logs the choice as a GitHub ticket.

## What happens when you start

**Opening menu (once):** one choice per line; pick with numbers.

- **A. Who decides?** 1 Autopilot · 2 I'll choose · 3 You decide
- **B. Depth** and **C. Approach** (only if A = 2)
- **D. Language**
- **E. Runtime choice** (ask me each topic, or auto)
- **F. Location** (global, detect from my question, choose a country, compare countries)
- Examples: **1** = Autopilot · **2 1 1 1 1 2** = I'll choose · **3 1 1 2** = You decide. No reply = You decide, English, Auto (it shows the pick), detect location.

**Autopilot (A = 1):** it picks everything and just answers, with one line at the top showing what it used. Reply **0** to switch it off.

**Runtime pick (each new topic, when not on Autopilot):** it shows the recommended runtimes with a short description and a calculated percentage. Reply **1** to set your own percentages, **2** to pick runtimes yourself, **3** to use the recommendation.

**Every answer** has three levels (basics, real-world experience, expert depth), a confidence label (Sure / Likely / Unsure), a safety note when stakes are real, and one next step.

**Percentages:** each runtime is scored on 5 checks (fit, exact sub-field, tools, safety match, status). They add up to 100 and only shape the answer; they never let a runtime break safety rules. Type **/why** to see the scores.

## Number shortcuts (after any answer)

| Number | What it does |
| --- | --- |
| 5 | Recap: what's covered, decided, next |
| 6 | Change the runtimes or percentages |
| 7 | Redo it simpler |
| 8 | Redo it deeper |
| 9 | Redo it more practical |
| 0 | Reopen the opening menu (also switches Autopilot off) |

## Commands

| Command | What it does |
| --- | --- |
| /scan | Full scan of the library now |
| /route [question] | Show which runtimes would be picked, without running |
| /use [runtime] | Ask for a specific lead runtime |
| /list | List all runtimes by family and status |
| /tools [runtime] | List a runtime's tools |
| /why | Explain the last choice, with the percentage score table |
| /audit | Check the whole library for problems |
| /add | Register a runtime you paste |
| /review [runtime] | Approve an auto-built card |
| /update [runtime] | New version, old one kept |
| /retire [runtime] | Retire, never delete |
| /recipe save | Save the current combination |
| /brain | What each brain part and sub-part did on the last answer |
| /sleep | Review the log, write lessons, suggest fixes |
| /map | Show every link in the library and any broken one |

## MLI challenges

| Say | What happens |
| --- | --- |
| MLI run now | One full challenge now |
| MLI schedule [when] [time] | Schedule runs; you approve it on a card |
| MLI pause / MLI resume | Pause or restart the schedule |
| MLI stop | Remove the schedule; results stay |
| MLI status / MLI history / MLI report | Schedule, past results, weekly report |

## Add a new runtime

Open **Issues → New issue → New runtime** and paste it. Your original is never changed. Claude builds it in the nine brain parts (Hard Rule 2), with a card marked "Auto-built by AI", and opens a pull request. Approve a card with **/review [runtime]**.

## Settings

Learning mode, pass marks and limits: [AUTONOMY.md](AUTONOMY.md). Say "pause learning" in any chat to stop the self-learning.
