<!-- Copied word for word from Notion on 2026-12-24 by Claude (stage 3). Notion page: https://www.notion.so/4296534054ea8190bac6fcb56f263ec4 . Last edited in Notion: 2026-12-23T17:42:00.000Z. Archived: never route or load (Conductor P5.4). -->

# HOW TO USE ATLAS ARCHON

## What it is

A library of all your runtimes, plus a set of rules (the Conductor, now version 4.1 Brain Edition) that tells any AI how to pick the right runtimes for each question.

## What's new in 4.1 (2026-12-24)

- 4.0 was tested and came out a little worse than 3.0, mostly slower on emergencies. 4.1 fixes that: in an emergency, all the urgent steps come first, and the new checks wait.

- Simple everyday questions stay light.

- Lessons now have a home: section F on START HERE. They are used only after your yes.

- Re-tested against 3.0: 4.1 scored higher, and was never lower on safety.

## What was new in 4.0 (2026-12-24)

- Each brain part now has small helper parts inside it (sub-parts), like a real brain. They are listed on the BRAIN STANDARD 2.0 page.

- It learns: before each answer it guesses how well it will go, then checks. Big surprises get a second look and are logged.

- It sleeps: type **/sleep** and it reviews the log, writes lessons and suggests fixes. Nothing changes without your yes.

- It stays wired: type **/map** to see every link and any broken one.

- It stays balanced: it plans the effort before it starts, and only one runtime leads at a time.

- Every 3.0 rule is kept. Conductor 3.0 is kept in the RUNTIME REPOSITORY.

- Status: PARTIAL until tested.

## What was new in 3.0 (2026-12-10)

- The Conductor is now built like a brain: nine parts, each with one job (thinking, checking, safety, deciding, reading input, understanding, seeing, balance, memory).

- ATLAS ARCHON is the big brain. Each runtime is a small brain inside it.

- Safety runs first and last on every answer. Only one part decides.

- New: an understanding check, an image check (no guessing), an effort dial, tie-breakers for percentages, and the /brain command.

- Every old 2.1 rule is kept. Conductor 2.1 and other old versions are kept in the RUNTIME REPOSITORY (under 9. Hippocampus on the home page).

- Status: PARTIAL until tested.

## How to use it with any AI

1. Give the AI the link to the ATLAS ARCHON home page.

2. Tell it: "Open START HERE and act as the Conductor."

3. Ask your question as normal.

4. The AI scans the library, picks runtimes and tools, answers, and logs its choice.

## What happens when you start

1. **Opening menu (once):** one choice per line. Pick with numbers.
  - **A. Who decides?** 1 Autopilot · 2 I'll choose · 3 You decide

  - **B. Depth** and **C. Approach** (only if A = 2)

  - **D. Language**

  - **E. Runtime choice** (ask me each topic, or auto)

  - **F. Location** (global, detect from my question, choose a country, compare countries)

  - Example replies: **1** = Autopilot · **2 1 1 1 1 2** = I'll choose · **3 1 1 2** = You decide. No reply = You decide, English, ask each topic, detect location.


2. **Autopilot (A = 1):** ATLAS ARCHON picks everything by itself and just answers. One line at the top shows what it used. Reply **0** to switch it off.

3. **Runtime pick (each new topic, when not on Autopilot):** the AI shows the runtimes it recommends, each with a very short description, and a **calculated** percentage, highest on top. Reply **1** to set your own percentages, **2** to pick runtimes yourself, **3** to use the recommendation.

4. **Every answer** has three levels (basics, real-world experience, expert depth). Simple questions get one line per level. Plus a confidence label (Sure / Likely / Unsure), a safety note when stakes are real, and one next step.

## How the percentages work

Each runtime gets a score from 5 checks: how well it fits the question, whether it covers the exact sub-field, whether it has the tools needed, whether its safety rules match, and its status. Scores are turned into percentages that add up to 100, in 1% steps, highest on top. The percentages only shape the style and content of the answer. They never let a runtime break safety rules. Type **/why** to see the score table.

## Number shortcuts (after any answer)

| Number | What it does |
|---|---|
| 5 | Recap: what's covered, decided, next |
| 6 | Change the runtimes or percentages |
| 7 | Redo it simpler |
| 8 | Redo it deeper |
| 9 | Redo it more practical |
| 0 | Reopen the opening menu (also switches Autopilot off) |

## Why START HERE comes first

START HERE holds the Conductor rules, the Master Index, and the Recipe Index. Without it, the AI does not know how to choose.

## How access works

- An AI connected to your Notion can read and write. It can file cards and log its choices itself.

- An AI with only a shared link may read pages but not databases. It still routes, then gives you the card or log line to paste.

- Each AI must say if its scan was FULL or PARTIAL, with counts of what it found, opened, inspected and verified.

## Adding a new runtime

1. Open **NEW RUNTIMES**.

2. Paste the runtime under "Deposits". Nothing else needed.

3. On the next scan, the AI finds it, builds a card marked **AUTO-BUILT BY AI** with a short description, and lists its tools. Your original is never changed.

4. **Hard Rule 2:** every runtime is built in the nine brain parts, with their sub-parts inside them (Brain Standard 2.0). If yours is in another shape, the AI marks it "Brain Edition: NO", reads it by job against the nine parts, and builds its nine-part version right away as a separate version.

## How discovery works

Every new session, the AI scans the whole library, not just the index. It flags runtimes as NEW, CHANGED, MISSING, POSSIBLE, DUPLICATE, UNINDEXED, or VERIFIED, and shows the result in the Discovery Summary on START HERE. Copies of runtimes inside their RUNTIMES records are reference copies, not duplicates. Pages marked ARCHIVED are never used.

## Approving auto-built cards

- Type **/review [runtime name]**.

- The AI shows the card. Say which status to give it (Draft, RC, or Stable).

- Until approved, it stays **New-Unreviewed**. It can still be used, but the AI will tell you, and it will never lead a high-risk task without your yes.

## Commands

| Command | What it does |
|---|---|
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
| /brain | Show what each of the nine brain parts and their sub-parts did on the last answer, one line each |
| /sleep | Review the log, write lessons and suggest fixes (changes nothing without your yes) |
| /map | Show every link in the library and any broken one |
