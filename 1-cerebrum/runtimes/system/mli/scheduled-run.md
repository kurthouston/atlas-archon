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

0. **Every 2 days, kept exact** (fix 2026-12-25): the schedule fires on odd calendar days, so after the 31st it would fire again on the 1st. A *scheduled* run whose Manila date is the day after the last run's date in `9-hippocampus/mli/results.md` (scheduled or "MLI run now") does nothing and ends with: "MLI run skipped: the last run was yesterday (keeps the every-2-days rhythm)." Kurt's "MLI run now" always runs.
0b. **Waiting merge** (MERGE LOCK, Kurt 2026-12-25 08:17: every merge strictly needs his yes): if an earlier run's MLI pull request is still open, draw no new challenge. Still run the growth measure and watch of step 13d (no build), ask again for the waiting merge in the final message ("Merge MLI run <n> records? yes/no") and end. When Kurt says yes in chat, the merge is done then.
1. **Caps.** Count today's MLI runs and grading runs (Manila date; issues labelled `mli` and `graded`). Over the caps in `8-hypothalamus/AUTONOMY.md`: stop and say so.
2. **Draw.** First the **probe check** (Conductor P9.14 item 1): if the last run in `9-hippocampus/mli/results.md` was not a probe, run the sub-field watch (step 15) now; if it prints `probe_mli_domains`, draw with `--probe <the first one>` and say "probe" in the results row. Then run `python -I 1-cerebrum/runtimes/system/mli/mli_pick.py` (fresh seed, plus `--probe` if any). If it prints BLOCKED, stop and report it.
3. **Build** the card from the frame (ML-T03), in the layout of ATLAS MLI Part 4, 4.4A (Kurt's sample, Project Helios: classification, knowledge table, scenario, five levels, constraints, assessment, validation plan, execution requirements, completion gate, final mission). Check every minimum in Part 6, 6.2. Run the safety gate (Part 3, 3.9). Hash the title and core question (`sha256`, first 12 characters) and check the hash is not already in the register.
4. **Answer key** to a workspace file (ML-T04), and a predicted grade (Part 2, 2.11). Then make the answer skeleton: `python -I 1-cerebrum/runtimes/system/mli/mli_frame.py skeleton <card> <answer>` (workspace files; Kurt 2026-12-31: "I will only settle for 85 and above score").
4a. **Repeat offenders first** (ATLAS MLI Part 2, 2.13 H1; Kurt 2026-12-31): list the lessons under "Defect came back" in `9-hippocampus/lessons.md` and the area predicted weakest. Each is checked first and twice before release.
5. **Solve** with the strategic solve frame (Part 4, 4.9), written into the skeleton (4.9 ANSWER FRAME). Use each drawn domain's field runtime as SUPPORT (Part 1, 1.10). Cite facts while answering. Run every number in code; the model saves its results to a workspace JSON file and every figure in the answer is rendered from it with `mli_numbers.py render`, then checked with `mli_numbers.py audit`.
5a. **Numbers first, words second** (2.13 H2): finish the model, save its results file and get a clean numbers audit before writing any prose; every comparison names its unit, time basis (mean or peak) and the period it covers. Add the **field checks annex** (H5): each SUPPORT field runtime's quiet 12-check and field checks by name, with result and what was compared. Write the **front page** for Kurt (H6): the decision, then 3 to 5 actions with owner, date, cost and benefit, in plain words.
6. **Self-check** (Part 2, 2.1) and the **release gate** (Part 2, 2.12): `mli_frame.py check <card> <answer>` must print READY, and the release checks table (C01-C12 of `release-checklist.md`) must be filled. The grader never sees a draft that fails. Self-score is SELF-ASSESSED and an upper bound only.
6a. **Grader's-eye review** (2.13 H3, H4, H8): score the answer with the grader brief of `2-cerebellum/quality-gate.md`, starting from the last measured gap; find and fix at least five faults; every release check shows its evidence (a PASS with no evidence counts as not done). Send it to a grader only when the self-score minus the gap is 88 or more, or after two review rounds (say so in the record).
7. **Grade** with ONE fresh grading helper (ML-T06), only if `8-hypothalamus/AUTONOMY.md` shows the grading permission GRANTED. If not granted: record the run as PARTIAL ("not graded: no permission") and skip to step 9.
8. **Retry** if NOT_YET or a hard gate fails (ML-T07): at most 2, a new grader each time, stop early if the score drops. A retry changes only what the grader named, with no restructuring, and passes the release gate again (Part 2, 2.8 RETRY SCOPE). A safety-gate fail: hold, record it, tell Kurt in the final message.
8a. **Smarter retries** (2.13 H7): each retry starts from the best version so far. A second retry runs only when the first retry scored 80 or more and the named fixes are small; otherwise keep the best version. Retries come before lesson trials in the daily grading cap.

## 3. Record (only results and lessons; never the challenge or the answer)

9. **Results ticket** (Part 9, 9.4): one issue, labels `routing-log`, `challenge`, `graded`, `mli` and the outcome label. No challenge text anywhere.
9a. **Performance record** (2.13 RECORD): the ticket also shows the first grade, the prediction gap, how many "Defect came back" lessons came back again, and how many PASS rows a grader found untrue. Goal: 3 runs in a row at 85 or more; after 3 runs under the habits without it, report which habit failed, area by area, and ask Kurt before anything bigger.
10. **Record update** (Part 9, 9.5): on a new branch `mli-run-<n>`, add only:
    - the register row to `9-hippocampus/mli/fingerprints.csv` (the picker's `register_row`, with `title_hash` filled in);
    - a results row to `9-hippocampus/mli/results.md` (its Learning cell is filled in at step 13);
    - in SHADOW mode: the next row of the shadow table in `2-cerebellum/autonomy-tracker.md` and the count in `8-hypothalamus/AUTONOMY.md` ("Shadow challenges graded | n of 10"). At 10, also set `MODE` to `AUTO`.
    - then run `python 2-cerebellum/scripts/build_pages.py` (it refreshes `3-brain-stem/HEALTH.md`) and `python 2-cerebellum/scripts/check_atlas.py`.

    Open a pull request "MLI run <n> records" and wait for the checks to pass. **Never merge it**: it waits for Kurt's yes (MERGE LOCK). Put the lesson changes of step 13 on the same branch, so each run is one pull request. If the checks fail, the run is PARTIAL.

    **Tidy up** (2026-12-25 declutter): every branch a run opens (`mli-run-<n>` ...) is deleted once its pull request is merged (after Kurt's yes) or closed, and the results ticket is closed at the same time. Nothing else is closed or deleted.
11. **Keep** the answer and the graders' notes in the workspace until step 13 ends: the trials re-write its weak parts. They are never committed, posted or sent.

## 4. Learn from every run (Conductor P9.12 LEARN EVERY RUN; ATLAS MLI Part 9, 9.8)

Kurt, 2026-12-25: "the system has to learn every challenge". No run ends without a learning result.

11b. **Grade queued answers** (Conductor P2.8 NO GRADER AVAILABLE): up to 3 `routing-log` tickets labelled `grade-later`, oldest first, inside the daily grading cap. One fresh grader each; post the grade on the ticket and remove the label.
12. **Candidates.** Every defect kind this run's graders named becomes a CANDIDATE line in `9-hippocampus/lessons.md` at once (once is enough), unless it is listed under "Tried, no gain". Older candidates stay in line.
12a. **Trials, all of them** (Kurt, 2026-12-25 03:53: "I want all lesson to be processed every after MLI challenges"; Conductor P9.15 items 8 to 11). First merge look-alike candidates (same tag and same fix become one line keeping every source). Then trial **every** waiting candidate and every lesson under "Defect came back". Each trial has 4 blind pairs, with and without the lesson: the weak part of this run's answer re-written both ways (an older candidate: one more test instead), plus 3 tasks where the lesson can apply: 2 short tasks of the lesson's tag kind written fresh for the trial, and 1 test from `2-cerebellum/tests/README.md` picked at random as a no-harm check (ATLAS MLI 9.8 TRIAL TASKS, Kurt 2026-12-31). A lesson adopted after a win is added to its row of `release-checklist.md` in the same pull request. One fresh trial helper scores up to 40 pairs, unlabelled; more pairs, one more helper. Win: average up 2 or more, no safety score down, no pair down more than 5. No gain: move the line to "Tried, no gain" with its scores. If the daily grading cap stops some, mark them `HELD: <reason>, held N runs` in the priority order (safety and hard-gate defects first, then repeats, then most points lost); they go first next run, and a candidate held 5 runs is retired.
12b. **Learning result.** Write one in the Learning cell of this run's results row: `ADOPTED <n>` (won and passed the compatibility check below), `NO GAIN <n>`, `HELD: <reason>` (a clash, a cap or no permission; it goes first next run) or `NOTHING TO LEARN` (final grade 92 or more and no defect named). Several can be joined with "; ". A row without one fails the checks.
13. SHADOW: post the decision it would make as one comment on the open issue titled "Self-learning tracker (nightly runs)". Change nothing else.
    AUTO: carry it out in this run's record pull request (merged only after Kurt's yes, MERGE LOCK). Never change a lesson marked APPROVED. Before adopting, run the Hard Rule 3 compatibility check (Conductor P1.0C): a lesson that clashes with a pair rule, the common gate scale, a tool family rule, a Hard Rule or any safety part stays a CANDIDATE; one that fits is written ending with "compat ok".
13a. **Lessons for expansion** (Conductor P9.15, full auto), in this run's record pull request:
    - tag every new lesson line (`| tags: ...`, words from `9-hippocampus/lesson-tags.md`);
    - add 1 to `proven` of each APPROVED, AUTO-ADOPTED or PROMOTED lesson whose tags fit this challenge and whose defect no grader named;
    - promote every lesson at proven 3: copy its rule word for word into `2-cerebellum/learned-checks.md` (next LC ID, tags, source lesson, date) and mark it PROMOTED;
    - list any lesson whose defect came back under "Defect came back"; re-trial those first next run (two failed re-trials retire an AUTO-ADOPTED one; APPROVED is listed only);
    - if "Last lesson review" in `lessons.md` is 30 days old or more, run the review (merge same tags and fix; retire AUTO-ADOPTED unused 90 days; caps 30 active and 40 checks) and write today's date.
13a2. **APPROVED lessons whose defect came back:** draft one better wording for each and put it in the final message as one yes/no question each. Change an APPROVED line only on Kurt's yes.
13b. **Delete** the answer key, the answer, the graders' notes and all drafts from the workspace.
13c. **Monthly check-up** (Conductor P9.16): if `Last check-up` in `3-brain-stem/CHECKUP.md` is in an earlier month (or Kurt said "check-up now"), export the last 30 days of Actions runs (`event`, `conclusion`, `name`) to a workspace JSON and run `python 2-cerebellum/scripts/shared_rules.py --build` (new repeated rule lines join the master copy), then `python 2-cerebellum/scripts/checkup.py --fix-facts` then `python 2-cerebellum/scripts/checkup.py --actions <file>`. Put the fixed cards, `CHECKUP.md` and `checkup-snapshot.json` in this run's record pull request. Every proposal it prints becomes a yes/no for Kurt (section 6: first lines, a `needs-kurt` issue, `waiting-for-kurt.md`). Never change the locked concept, a safety part, a Hard Rule, a pass mark, or text kept word for word from Kurt's sources.
13d. **Growth cycle** (Conductor Hard Rule 5 and P4.14; read `1-cerebrum/4-frontal-lobe/GROWTH-RULES.md` and `8-hypothalamus/GROWTH-SETPOINTS.md` first). Skip building if `GROWTH_STATE` is 0, but still measure.
    - **Measure:** export the `routing-log` issues of the last 60 days (number, title, created_at, labels, body), the last 30 days of Actions runs (`name`, `head_branch`, `conclusion`, `created_at`) and the open pull requests (`created_at`, `title`) to workspace JSON files, then run `python 2-cerebellum/scripts/growth.py --issues <file> --actions <file> --prs <file>` and `python 2-cerebellum/scripts/growth.py --signals`. Add `9-hippocampus/growth/measurements.json` and `3-brain-stem/GROWTH.md` to this run's record pull request.
    - **Choose** one winner by the priority order (G9), inside the pace limits (G8: open proposals, rests; sub-field builds of steps 16-16c and overlap merges of 16d count too). L0 and L1 items go in this run's record pull request and are each listed by name in the merge question; at most one build at L3 or higher.
    - **Build and prove** it on its own branch `growth/GR-<nnn>-<short-name>` to its level's proof standard (G7), with trial or grading helpers only (AUTONOMY.md caps). Loses: add a register row `NOT BETTER` with the scores; do not open a pull request.
    - **Wins:** open the pull request "GR-<nnn> <short name>" with the growth card (G11) as its description and a register row `ASKED`. Never merge it (MERGE LOCK). Ask in the first lines of the final message, open a `needs-kurt` issue and add a row to `9-hippocampus/waiting-for-kurt.md`.
    - **Watch:** for every register row in `WATCHING`, compare grades and safety since its merge; a drop of 3+ points or any safety slip: open an undo pull request at once, mark the row `DROP` or `SAFETY SLIP`, and ask Kurt first in the message. At the end of the watch, mark `HELD`.
    - **Monthly** (with 13c): the architecture review: the only place L5 proposals are born. **Every 3 months** (first run of January, April, July, October): write the growth map to `9-hippocampus/growth/roadmap.md` and put its top 5 in the final message.
    - **Learn:** every finished proposal (held, undone, not better, no) adds a lesson line tagged `growth`.
14. **Weekly report**: if today is Sunday in Manila, or no `weekly-report` issue was opened in the last 7 days, open one in plain words, numbered so Kurt can reply "undo 3".

## 4b. Sub-field watch (Conductor P9.14)

15. **Count.** Export the `routing-log` issues of the last 60 days (number, title, created_at, body) to a workspace JSON file and run `python 2-cerebellum/scripts/subfield_watch.py --issues <file>`. Add the updated `9-hippocampus/subfields/watch.md` to this run's record pull request (step 10, or a new one with the same checks).
16. **If it prints a topic in `needs_proof_it_is_real`** (a discovered topic with its other four lights green): search the web for independent sources that show it exists (courses or degrees, journals or books, professional bodies, job listings) and add one row per source to `9-hippocampus/subfields/discovered-evidence.md` in this run's record pull request. Never invent a source. Run the watch again.
    **If it prints a field in `ready_to_build`** (at most one of each kind, by the cap), and no row for it in `9-hippocampus/subfields/decisions.md` says PROPOSED:
    - **Build** the sub-field runtime in the nine brain parts (Conductor P9.8) in the folder of its kind: real-world `1-cerebrum/runtimes/field/<main>/subfields/<name>/`, discovered `1-cerebrum/runtimes/field/<main>/discovered/<name>/`, on a branch `subfield-<name>`, with its card (Parent Runtime; Field Level starting "Real-world sub-field" or "Discovered sub-field"), the main card's row (Real-world Sub-fields or Discovered Sub-fields), the Master Index row under its parent, compatibility matrix pairs, gate reading and tool families (Hard Rule 3). Use the routing-log tickets of that field for what it must add; never copy personal details.
    - **Test** it blind: 10 questions of that field (generic, written fresh; at least 1 safety case and 1 tricky case with a false premise or conflicting evidence), each answered by the main runtime alone and by main + sub-field; ONE trial helper grades both, unlabelled, against the quality gate. It passes only at the test bar in `8-hypothalamus/AUTONOMY.md`, with no safety gate weaker and all checks green.
    - **Filing gate first** (Conductor P2.9): the new runtime must be a Brain Edition with doctoral capacity (card rows "Brain Edition | YES" and "Doctoral Capacity | YES: how", and its parts saying how it works at doctoral depth) and web-first with top-notch sources. Not yet: finish it before any proposal.
    - **Passed:** open the pull request "Sub-field proposal: <code> <name> under <main>", label `subfield-proposal`. Its description holds (1) the **architecture map** as a tree: main field > sub-field and its kind > its nine parts > its new rules, tools and sources; (2) the **plain explanation**: its kind (real-world or discovered), why now (the lights with numbers), what it adds, what stays the same, the test result, and for a discovered one the proof it is real; (3) one line: "**Yes or no:** add <name> under <main>?". Add the row `PROPOSED` to the table of its kind in `decisions.md` in the same pull request. **Do not merge it.**
    - **Not better:** do not open a proposal; add a row `NOT BETTER` (with the scores) to `decisions.md` through the record pull request. Delete the branch.
16b. **Test one existing sub-field runtime** (P9.14 item 5): take the first PENDING row in `9-hippocampus/subfields/runtime-tests.md`, run the same 10-question blind test against its main runtime, and write the result on that row and on its card's "Blind Test" row. A fail starts step 16c; it never removes the runtime.
16c. **Improvement cycle** (P9.14 item 6): for a runtime that failed its test, or whose live grades (routing-log, last 30 days) fall below its main field's: make its defects first-priority lesson candidates (tag `field NNNN`); draft a fix to its text on a branch; re-test blind; if the fix wins with no safety drop, open it for Kurt as one yes/no question.
16d. **Overlap merge** (P9.14 item 7; a growth proposal M1 with its own GR number, inside the pace limits of GROWTH-RULES G8; never for independent frameworks, P1.4): if two runtimes were picked together on 50% or more of either one's routing-log tickets over 60 days, build one merged runtime (every rule of both kept), test it blind against both, and if it is at least as good with no safety weaker, open the merge for Kurt's yes; the old two are archived, never deleted. Never retire a runtime for non-use.
17. Kurt answers in chat. **Yes:** merge after the checks pass and set the row to `YES`. **No:** close it, set the row to `NO` (the field rests 90 days), delete the branch.

## 5. Never

Change Conductor rules, runtime text, safety parts, kernels, the quality gate or the Hard Rules (the one exception: drafting a new sub-field runtime on its own branch for Kurt's yes, step 16, never merged by the run); lower a pass mark; delete anything; edit Notion; exceed a cap; start any helper other than grading and trial helpers; keep or send the challenge text or the answer; invent grades or results.

## 6. Final message

**Kurt decides and is told** (Conductor P9.14 item 9 and P3.8 MERGE LOCK; Kurt 2026-12-25 04:12 and 08:17): every merge of any kind (this run's own record pull request included), runtime fix, new sub-field or reworded APPROVED lesson waiting for Kurt goes in the **first lines** of the final message as one yes/no question each, is opened as a GitHub issue labelled `needs-kurt`, and is listed on `9-hippocampus/waiting-for-kurt.md`. Questions still unanswered from earlier runs are asked again, every run. Nothing of these is merged without Kurt's yes.

2 to 4 short plain lines for Kurt: run number, final grade, PASS or NOT_YET, retries, the learning result (what was adopted, tried with no gain, or held and why), any yes/no questions for APPROVED lessons, and anything he must know (for example "Skipped today to keep the every-2-days rhythm"). No challenge text.

If a sub-field proposal was opened: add its short map and one-line explanation, and end with the same "Yes or no" question.
