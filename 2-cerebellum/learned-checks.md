# Learned checks

Lessons that proved themselves (proven 3 or more, Conductor P9.15) become checks here. **Every runtime runs the checks tagged `general` or with its own tags before release** (INHERITED LESSONS in each runtime's Part 2), and the grader checks them too (quality gate). The file is read fresh each time, so a new check reaches every runtime at once, including runtimes built later.

Rules (full auto, Kurt 2026-12-25 03:35):
- Checks are added, merged and retired by the MLI runs, through pull requests that pass every check; each change is listed in the weekly report, and Kurt can undo it ("undo 3").
- A check only adds care. It never weakens a safety part, a Hard Rule, a house rule or a pass mark. If one seems to, the safety part wins and the clash is logged as a defect.
- At most 40 checks; above that, merge checks with the same tags and fix.
- REOPENED (Conductor P2.10): a check whose mistake returned after promotion is marked REOPENED. It still runs, and its cause is fixed first. The mark comes off after its lesson holds 3 more graded runs.
- Each check names its source lesson (date and pattern), word for word.

| ID | Check | Tags | Source lesson | Since |
| --- | --- | --- | --- | --- |
| LC-001 | For "which first" questions, cite evidence of what the fix achieved, plus at least one piece of counter-evidence | evidence, strategy | Evidence showed how big a problem is, not that the fix works | 2026-12-31 (MLI run 4, proven 3); REOPENED 2026-12-31: its mistake returned in MLI run 7 (no outside evidence that the chosen fix works); the check still runs |
| LC-002 | Ground each causal link in evidence, then test the headline by adding plausible links and removing doubtful ones; call it a finding only if it survives both, and show the test | numbers, strategy | A causal model's headline came from the author's own choice of links | 2026-12-31 (MLI run 4, proven 3); REOPENED 2026-12-31: its mistake returned in MLI run 5; the check still runs |
| LC-003 | Test a ranking with random weights and score noise, report each option's share of wins, and say which single score change would flip the winner | strategy, numbers | A ranking rested on judgement scores alone | 2026-12-31 (MLI run 5, proven 3) |
| LC-004 | For tests and challenges, write the predicted outcome first so the gap can be measured | process, calibration | A test was answered outside the Conductor, so no prediction was logged | 2026-12-31 (MLI run 5, proven 3) |
| LC-005 | Treat a self-score as an upper bound: subtract the last measured gap, state the likely range, and get an independent grade for every test | calibration | The self-score was 5 points above the independent grade, and the prediction 9 points above | 2026-12-31 (MLI run 5, proven 3); REOPENED 2026-12-31: its mistake returned in MLI run 7 (a range above the record it quoted); the check still runs |
| LC-006 | Run each risk alone, then all together, through one method for every option | risk, strategy | Shocks were combined so one hid another, and options were compared under different shocks (MLI run 2) | 2026-12-31 (MLI run 5, proven 3); REOPENED 2026-12-31: its mistake returned in MLI run 6 (the requested plan was not run through the shocks at first); the check still runs |
| LC-007 | Commit at least the lowest cumulative cash plus a buffer, or name the loan and its cost | money, risk | Committed money was less than the plan's lowest cash point, and no loan was named (MLI run 2) | 2026-12-31 (MLI run 5, proven 3) |
