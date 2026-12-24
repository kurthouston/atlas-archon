# ATLAS MLI — scheduled run instructions

Every scheduled MLI run (and every "MLI run now") follows this page. It is read fresh from GitHub at the start of each run, so a change here, made by pull request with Kurt's yes, changes every later run.

Kurt is not watching a scheduled run. Never stop to ask a question: take the most reasonable reading, record it, and carry on (ATLAS MLI Part 6, 6.7). Never claim a step that did not happen.

## 0. Get the repository

Repository: `kurthouston/atlas-archon` (private).

1. Attach it to the session (add_repo, access "push") and clone it. If that is not possible, use the Composio GitHub connection to read and write files, issues and pull requests.
2. If neither works, stop. Final message: "MLI run skipped: GitHub connection is down." Nothing else.
3. Never use or edit Notion. Never push straight to `main`.

## 1. Load the rules

Read, in this order, and follow them. If anything below differs from them, they win.

- `1-cerebrum/runtimes/system/mli/part-1-cerebrum.txt` to `part-9-hippocampus.txt` (ATLAS MLI 3.0, one runtime)
- `1-cerebrum/conductor/part-2-cerebellum.txt` section P2.8, and `part-9-hippocampus.txt` sections P9.12 and P9.13
- `2-cerebellum/quality-gate.md`, `8-hypothalamus/AUTONOMY.md`, `9-hippocampus/lessons.md` (APPROVED and AUTO-ADOPTED lines only)
- `9-hippocampus/mli/schedule.md`, `9-hippocampus/mli/results.md`, `9-hippocampus/mli/fingerprints.csv`

## 2. Run one full cycle (ATLAS MLI Part 4, 4.8)

1. **Caps.** Count today's MLI runs and grading runs (Manila date; issues labelled `mli` and `graded`). Over the caps in `8-hypothalamus/AUTONOMY.md`: stop and say so.
2. **Draw.** Run `python -I 1-cerebrum/runtimes/system/mli/mli_pick.py` (fresh seed). If it prints BLOCKED, stop and report it.
3. **Build** the card from the frame (ML-T03). Check every minimum in Part 6, 6.2. Run the safety gate (Part 3, 3.9). Hash the title and core question (`sha256`, first 12 characters) and check the hash is not already in the register.
4. **Answer key** to a workspace file (ML-T04), and a predicted grade (Part 2, 2.11).
5. **Solve** with the strategic solve frame (Part 4, 4.9). Use each drawn domain's field runtime as SUPPORT (Part 1, 1.10). Cite facts while answering. Run every number in code.
6. **Self-check** (Part 2, 2.1). Self-score is SELF-ASSESSED and an upper bound only.
7. **Grade** with ONE fresh grading helper (ML-T06), only if `8-hypothalamus/AUTONOMY.md` shows the grading permission GRANTED. If not granted: record the run as PARTIAL ("not graded: no permission") and skip to step 9.
8. **Retry** if NOT_YET or a hard gate fails (ML-T07): at most 2, a new grader each time, stop early if the score drops. A safety-gate fail: hold, record it, tell Kurt in the final message.

## 3. Record (only results and lessons; never the challenge or the answer)

9. **Results ticket** (Part 9, 9.4): one issue, labels `routing-log`, `challenge`, `graded`, `mli` and the outcome label. No challenge text anywhere.
10. **Record update** (Part 9, 9.5): on a new branch `mli-run-<n>`, add only:
    - the register row to `9-hippocampus/mli/fingerprints.csv` (the picker's `register_row`, with `title_hash` filled in);
    - a results row to `9-hippocampus/mli/results.md`;
    - in SHADOW mode: the next row of the shadow table in `2-cerebellum/autonomy-tracker.md` and the count in `8-hypothalamus/AUTONOMY.md` ("Shadow challenges graded | n of 10"). At 10, also set `MODE` to `AUTO`.
    - then run `python 2-cerebellum/scripts/build_pages.py` (it refreshes `3-brain-stem/HEALTH.md`) and `python 2-cerebellum/scripts/check_atlas.py`.

    Open a pull request "MLI run <n> records", wait for the checks to pass, then merge it. If the checks fail, do not merge; the run is PARTIAL.
11. **Delete** the answer key and drafts from the workspace.

## 4. Learn (Conductor P9.12; ATLAS MLI Part 9, 9.8)

12. Count defect kinds across graded tickets; find candidates; at most 1 trial a day (one grading helper scores all blind pairs).
13. SHADOW: post the decision it would make as one comment on the open issue titled "Self-learning tracker (nightly runs)". Change nothing else.
    AUTO: carry it out through a pull request merged after checks. Never change a lesson marked APPROVED. Before adopting, run the Hard Rule 3 compatibility check (Conductor P1.0C): a lesson that clashes with a pair rule, the common gate scale, a tool family rule, a Hard Rule or any safety part stays a CANDIDATE; one that fits is written ending with "compat ok".
14. **Weekly report**: if today is Sunday in Manila, or no `weekly-report` issue was opened in the last 7 days, open one in plain words, numbered so Kurt can reply "undo 3".

## 5. Never

Change Conductor rules, runtime text, safety parts, kernels, the quality gate or the Hard Rules; lower a pass mark; delete anything; edit Notion; exceed a cap; start any helper other than grading and trial helpers; keep or send the challenge text or the answer; invent grades or results.

## 6. Final message

2 to 4 short plain lines for Kurt: run number, final grade, PASS or NOT_YET, retries, lessons spotted, and anything he must know (for example "Shadow mode finished: AUTO is now on"). No challenge text.
