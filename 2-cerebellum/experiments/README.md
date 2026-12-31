# Experiments: try a change, keep only what wins

The cerebellum learns by trying, measuring and correcting. This is where Atlas Archon tries changes on itself. One file per experiment (`EXP-001.json`), written by `2-cerebellum/scripts/experiment.py`. Every experiment stays here, the lost ones too, so the same idea is not tried twice.

| Kind | What is tried | If it wins |
| --- | --- | --- |
| ADD | A new line, check or step | Merged like any won change (Conductor P3.8) |
| ORDER | The order of steps on a run or help page | Same |
| SCRIPT | A check in code in place of more words | Same |
| REWORD | The same rule in better words | Kurt decides |
| MOVE | A rule that few jobs need goes to a recall file | Kurt decides |
| REMOVE | A rule that seems to change nothing is left out | Kurt decides; the old text goes to the archive |

**The order, held by code**

1. Say which mistake or cost the change is for (`new`).
2. Write the change and freeze it (`freeze`). It cannot be changed after this.
3. Only then write round 1: 8 new tasks or more, one marked SAFETY and one NO-HARM (`tasks`).
4. A fresh helper answers with the old and the new version; another helper grades blind, without knowing which is which (`score`).
5. Round 2 with new tasks. Then `decide`.

**What wins.** Both rounds: average up 2 or more, no safety score lower, no task down more than 5. A change that makes the system lighter (MOVE, REMOVE) needs a tie or better, with the same guards. One lost round ends the experiment.

**Never.** Safety parts, kernels, Hard Rules, the concept and the settings pages can only get an ADD. No second try with the same change. Tasks, answers and grader reports of each round are kept in `9-hippocampus/cases/experiments/` (`case_file.py save experiment EXP-002 <folder>` when the experiment is decided); a used task is never used again, and no helper gets a `cases` folder. EXP-001 was run before this rule. An experiment uses the grading helpers and caps of `8-hypothalamus/AUTONOMY.md`.

Idea from LifeOS (MIT), in our own words.
