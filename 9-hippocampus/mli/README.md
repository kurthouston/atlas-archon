# MLI records

Memory for [ATLAS MLI 3.0](../../1-cerebrum/runtimes/system/mli/README.md), the challenge runtime.

| File | What it holds |
| --- | --- |
| [results.md](results.md) | One row per run: grades, retries, result |
| [cases/](cases/README.md) | The case file of every challenge from run 8 on: card, key, each graded answer, each grader's report, and the review |
| [fingerprints.csv](fingerprints.csv) | The no-repeat register: the coded frame of every challenge (fields, levels, dimensions, time frame, region, problem type, twist) and its seed. Not the challenge itself |
| [grader-checks.csv](grader-checks.csv) | Two blind grades of the same answer, one row per run: shows how much grades move by chance |
| [schedule.md](schedule.md) | Whether MLI is scheduled, and when |

**How it works, in short:** a run draws a random frame with code ([1-cerebrum/runtimes/system/mli/mli_pick.py](../../1-cerebrum/runtimes/system/mli/mli_pick.py)), checks it was never used, builds a deep strategic challenge, solves it, has a fresh helper grade it, retries up to 2 times if it falls short, then keeps the results, the lessons and the whole challenge in its case file.

The picker was tested on 400 runs in a row: every frame was new.
