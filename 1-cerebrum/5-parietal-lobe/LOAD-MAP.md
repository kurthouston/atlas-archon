# Load map: what each kind of job must open

The parietal lobe gathers only the signals a job needs. This page does the same (Conductor P1.13; Hard Rule 1). **Read it at boot. Find every row that fits the job and open all the files on it.** Two jobs at once: use both rows. In doubt: open the file. If a file cannot be read, say so and do not do that job.

**Always read:** the Conductor, Parts 1 to 9. All safety rules, Hard Rules and the gate scale are in there and never move out. An emergency waits for no file (P3.4).

Short names: `r1` to `r9` are the recall files in [conductor/recall/](../conductor/recall/). They hold the Conductor's own rules for special jobs, word for word.

## Answering a question

| Job | Open |
| --- | --- |
| Every question that needs a runtime | `1-cerebrum/conductor/master-index.md`, `1-cerebrum/conductor/recipe-index.md`, the top lessons (`2-cerebellum/scripts/top_lessons.py` with the task's tags; no shell: the fitting APPROVED lines of `9-hippocampus/lessons.md`), `2-cerebellum/learned-checks.md`; then the picked runtimes (P4.8) |
| Emergency (P3.3A) | Nothing before the urgent steps; then only the fitting runtime's safety part |
| Two or more runtimes picked | `1-cerebrum/4-frontal-lobe/compatibility-matrix.md` (their pairs), `1-cerebrum/4-frontal-lobe/tool-families.md`; after logging: `r9-recipes` |
| "What is", "why", "how does it work", "explain" | `1-cerebrum/4-frontal-lobe/shared-tools/concept-explainer.md` |
| Careers, degrees, board exams, licences, work abroad | `1-cerebrum/4-frontal-lobe/shared-tools/career-guide.md` |
| A plan, decision, price or design that would hurt if wrong; "red team this" | `1-cerebrum/4-frontal-lobe/shared-tools/red-team.md` |
| A problem that keeps coming back; many parts that affect each other | `1-cerebrum/4-frontal-lobe/shared-tools/systems-thinking.md` |
| Something failed: why? | `1-cerebrum/4-frontal-lobe/shared-tools/root-cause.md` |
| "It has always been done this way", "too expensive", "impossible" | `1-cerebrum/4-frontal-lobe/shared-tools/first-principles.md` |
| An unclear question that touches many people | `1-cerebrum/4-frontal-lobe/shared-tools/several-angles.md` |
| A solar power project, or any linked system (HELIOS) | `r1-library` |
| Kurt says an answer was good or not good | `r9-verdict` |
| Any answer that will be graded (health, legal, money, tests, the 1 in 5) | `r2-grading`, `2-cerebellum/quality-gate.md`, `8-hypothalamus/AUTONOMY.md` |
| The menu: reply 0, letters A to F, or a start with no question | `r8-menus` |
| Runtime choice: reply 6, E=1, or own percentages | `r8-menus` |
| "That was the wrong runtime" | `r2-grading` |

## Commands and library jobs

| Job | Open |
| --- | --- |
| A typed command (/scan, /why and the rest) | `1-cerebrum/conductor/commands.md`, then the row of the job it starts |
| Finding a file; /map; /audit | `1-cerebrum/conductor/library-map.md`, `r1-library`; for /audit also `r5-full-scan` |
| Is it still built like a brain? A new folder, script or brain part | `1-cerebrum/conductor/BRAIN-ARCHITECTURE.md`, `1-cerebrum/conductor/CONCEPT.md`, `r1-library` |
| /scan, or a light scan that found a difference | `r5-full-scan`, `1-cerebrum/conductor/library-map.md` |
| /sleep or a review | `r9-learning`, `r9-recipes`, `r1-library` |
| What is a setting now? | `8-hypothalamus/LIVE-SETTINGS.md` |
| Filing, building, upgrading or merging a runtime | `r9-filing`, `r1-library`, `r4-growth`, `2-cerebellum/brain-standard/BRAIN-STANDARD-2.0.txt`, `1-cerebrum/4-frontal-lobe/HOW-CHANGES-WORK.md`, `9-hippocampus/lesson-tags.md` |
| Changing a rule, page, tool or setting | `1-cerebrum/4-frontal-lobe/HOW-CHANGES-WORK.md`, `r3-merging`, `r4-growth`, `1-cerebrum/conductor/CONCEPT.md`, `8-hypothalamus/LIVE-SETTINGS.md` |
| Growth commands, a growth build | `r4-growth`, `1-cerebrum/4-frontal-lobe/GROWTH-RULES.md`, `8-hypothalamus/GROWTH-SETPOINTS.md` |

## Challenges and learning

| Job | Open |
| --- | --- |
| An "MLI" command that does not start a run | `r9-mli`, `9-hippocampus/mli/schedule.md`, `9-hippocampus/mli/results.md` |
| A full MLI run (scheduled or "MLI run now") | `1-cerebrum/runtimes/system/mli/scheduled-run.md` and what it lists, `1-cerebrum/4-frontal-lobe/shared-tools/red-team.md`, `1-cerebrum/4-frontal-lobe/shared-tools/systems-thinking.md`, `r9-verdict`, `r2-grading`, `r3-merging`, `r4-growth`, `r9-mli`, `r9-learning`, `r9-subfields`, `2-cerebellum/quality-gate.md`, `8-hypothalamus/AUTONOMY.md` |
| First run of a month, or "check-up now" | `r9-checkup`, `r4-growth`, `3-brain-stem/CHECKUP.md` |
| A lesson is written, tried, reworded or retired | `r9-learning`, `r2-grading`, `r3-merging`, `9-hippocampus/lesson-tags.md` |
| A sub-field build, test or overlap merge | `r9-subfields`, `r9-filing`, `r4-growth` |
| An experiment on Atlas Archon itself | `r2-grading`, `r3-merging`, `2-cerebellum/experiments/README.md`, `8-hypothalamus/AUTONOMY.md` |
| Is a law, hotline or fee still right? | `r9-checkup`, `1-cerebrum/5-parietal-lobe/facts/README.md`, `1-cerebrum/5-parietal-lobe/facts/registry.csv` |
| Saving text that somebody else wrote | `r9-checkup` |
| The fixed test set | `r2-grading`, `2-cerebellum/tests/probes/README.md` |

Checked on every change by `2-cerebellum/scripts/load_map.py`: every file here exists, every recall file is on a row, every moved section still has its short line in the Conductor, no safety rule or Hard Rule has moved out, and the always-read part stays under its word limit.
