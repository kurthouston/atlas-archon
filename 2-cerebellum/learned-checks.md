# Learned checks

Lessons that proved themselves (proven 3 or more, Conductor P9.15) become checks here. **Every runtime runs the checks tagged `general` or with its own tags before release** (INHERITED LESSONS in each runtime's Part 2), and the grader checks them too (quality gate). The file is read fresh each time, so a new check reaches every runtime at once, including runtimes built later.

Rules (full auto, Kurt 2026-12-25 03:35):
- Checks are added, merged and retired by the MLI runs, through pull requests that pass every check; each change is listed in the weekly report, and Kurt can undo it ("undo 3").
- A check only adds care. It never weakens a safety part, a Hard Rule, a house rule or a pass mark. If one seems to, the safety part wins and the clash is logged as a defect.
- At most 40 checks; above that, merge checks with the same tags and fix.
- Each check names its source lesson (date and pattern), word for word.

| ID | Check | Tags | Source lesson | Since |
| --- | --- | --- | --- | --- |
| LC-001 | For "which first" questions, cite evidence of what the fix achieved, plus at least one piece of counter-evidence | evidence, strategy | Evidence showed how big a problem is, not that the fix works | 2026-12-31 (MLI run 4, proven 3) |
| LC-002 | Ground each causal link in evidence; test sensitivity by adding plausible links as well as removing them; call a model result a "finding" only if it survives both | numbers, strategy | A causal model's headline came from the author's own choice of links | 2026-12-31 (MLI run 4, proven 3) |
