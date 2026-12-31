# Growth set points

Every number the Growth Engine uses ([GROWTH-RULES.md](../1-cerebrum/4-frontal-lobe/GROWTH-RULES.md); Conductor Hard Rule 5 and P4.14). Kurt can change any line by saying so; the change goes in as a pull request and merges after his yes (MERGE LOCK). `growth.py` reads the values from the `Value` column, so keep each one a plain number. Challenge runs never change this page by themselves (Conductor P3.8 SETTINGS PAGES).

| Key | Setting | Value |
| --- | --- | --- |
| GROWTH_STATE | Growth building on (1) or paused (0) ("growth pause" / "growth resume") | 1 |
| PASS_MARK | Pass mark used by the Quality light (the quality gate's) | 85 |
| QUALITY_AMBER_FLOOR | Average grade below this is RED | 80 |
| QUALITY_RUNS | Runs in the average | 5 |
| MIN_RUNS_FOR_QUALITY | Runs needed before the two run-based Quality signs count | 3 |
| MEASURE_MAX_AGE_DAYS | Outside measurements older than this count as not measured (days) | 14 |
| FIRST_TRY_GREEN | First-try passes in the last 10 runs for GREEN | 5 |
| FIRST_TRY_AMBER | First-try passes in the last 10 runs for AMBER | 3 |
| HARD_GATE_RED | Hard-gate fails in the last 10 runs for RED | 2 |
| MAIN_FIELDS | Main fields of study that must have a runtime | 11 |
| NO_FIT_GREEN_PCT | Questions with no fitting runtime, GREEN at or below (%) | 5 |
| NO_FIT_RED_PCT | Questions with no fitting runtime, RED above (%) | 15 |
| NOT_FILED_ASKS | Times a not-filed runtime is asked for in 60 days before AMBER | 5 |
| READY_WAIT_DAYS | Days a READY sub-field may wait before AMBER | 30 |
| DEFECT_BACK_AMBER | Adopted lessons whose defect came back, AMBER from | 2 |
| DEFECT_BACK_RED | Adopted lessons whose defect came back, RED from | 4 |
| LEARNED_CHECKS_CAP | Learned checks cap | 40 |
| TOP_LESSONS | Lessons picked for one task by top_lessons.py (Conductor P9.6) | 8 |
| LEARNED_CHECKS_AMBER | Learned checks, AMBER from | 36 |
| PART_MAX_LINES | Longest part allowed (preserved runtimes exempt) | 600 |
| CORE_MAX_WORDS | Words allowed in the always-read Conductor, Parts 1 to 9 (Conductor P1.13) | 17000 |
| PART_GROWTH_PCT | Part growth since the last check-up that raises S1 (%) | 20 |
| COPIES_RED | Loose copied rule lines, RED from | 20 |
| CI_FAIL_AMBER | Failed checks on main in 30 days, AMBER from | 1 |
| CI_FAIL_RED | Failed checks on main in 30 days, RED from | 3 |
| OVERLAP_PCT | Pair picked together on this share of either one's tickets (%) | 50 |
| OVERLAP_MIN_TICKETS | Tickets needed before the overlap sign counts | 10 |
| WAITING_MERGE_DAYS | Days a merge may wait for Kurt before AMBER | 14 |
| WINDOW_DAYS | Look-back window for routing-log signs (days) | 60 |
| GAP_MIN | No-fit questions in one area before S4 | 5 |
| STRUGGLE_RUNS | Low-scoring runs in a field before S5 | 2 |
| FRICTION_CI | Failed checks in 30 days before S6 | 3 |
| FRICTION_PARTIAL | PARTIAL runs in 30 days before S6 | 2 |
| CLASH_MIN | Logged clashes for one pair before S7 | 3 |
| SYNERGY_TOGETHER | Times picked together before S9 | 5 |
| SYNERGY_GAIN | Grade gain over their own average for S9 (points) | 3 |
| LESSON_PRESSURE | Active lessons tagged to one runtime before S10 | 5 |
| TOOL_SIMILAR_PCT | Wording overlap for a tool merger M2 (%; checked by the run when it builds the merger) | 80 |
| RECIPE_SIMILAR_PCT | Same supports for a recipe merger M4 (%; checked by the run when it builds the merger) | 80 |
| RULE_SIMILAR_PCT | Line similarity for one wording M6 (%; checked by the run; never for word-for-word text) | 90 |
| BUILDS_PER_RUN | Growth builds (L3+) per MLI run | 1 |
| OPEN_TOTAL | Growth proposals open at once | 3 |
| OPEN_L4_PLUS | Of those, at level L4 or higher | 1 |
| OPEN_PER_RUNTIME | Of those, per runtime | 1 |
| REST_AFTER_NO_DAYS | Rest for the same target and kind after "no" or NOT BETTER | 30 |
| SUBFIELD_REST_AFTER_NO_DAYS | A sub-field's rest after Kurt's "no" (P9.14; a failed test rests 30, AUTONOMY.md) | 90 |
| REST_AFTER_UNDO_DAYS | Rest after an undo | 60 |
| WATCH_DAYS | Watch after a merge | 30 |
| WATCH_DAYS_L5 | Watch after an L5 merge | 60 |
| UNDO_DROP_POINTS | Quality drop that prepares an undo (points; same as Conductor P3.8 AUTO-UNDO SCOPE) | 5 |
| BLIND_TEST_QUESTIONS | Questions in a blind test (1+ safety, 1+ tricky) | 10 |
| WIN_MARGIN | Average gain a change must reach (points) | 2 |
| MAX_SINGLE_DROP | Largest drop allowed on one question (points) | 5 |
| ROADMAP_MONTHS | Growth map every this many months | 3 |
| ROADMAP_TOP | Places listed on the growth map | 5 |
| FOCUS_DAYS | How long "growth focus [field]" lasts | 30 |
