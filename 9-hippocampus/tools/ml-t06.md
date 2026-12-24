# ML-T06 Independent Grader Brief

<!-- RECORD:tool | one field per row; edit values only -->

| Field | Value |
| --- | --- |
| Tool Name | Independent Grader Brief |
| Restrictions | Needs Kurt's standing permission in AUTONOMY.md (grading helpers only). |
| What It Does | Gives a fresh grading helper the card, answer, key, quality gate, MLI scoring and active lessons; returns both scores, hard gates and defect lines. |
| Dependencies | ATLAS MLI 3.0 Part 4 (4.7) |
| Tool ID | ML-T06 |
| Tool Family | TF18 MLI challenge tools (1-cerebrum/4-frontal-lobe/tool-families.md) |
| Validation Requirements | Grader never saw the drafting; stricter score decides. |
| Status | Active |
| Trigger | Answer ready; each retry |
| Overlaps With | ML-T07 (retry) |
| Parent Runtime | [ATLAS MLI 3.0](../../1-cerebrum/runtimes/system/mli/README.md) |
| Outputs | MLI score and band; gate score; hard gates; defects; PASS or NOT_YET |
| Function | Cerebellum — independent assessment (E6) |
| Inputs | Card, answer, key, quality-gate.md, lessons |
