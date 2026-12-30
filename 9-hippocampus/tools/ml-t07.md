# ML-T07 Retry Coach

<!-- RECORD:tool | one field per row; edit values only -->

| Field | Value |
| --- | --- |
| Tool Name | Retry Coach |
| Restrictions | At most 2 retries; stop early if a retry scores lower; safety fail is held. |
| What It Does | On NOT_YET or a gate fail, fixes only what failed, keeps the rest, and sends the revision to a new fresh grader. |
| Dependencies | ATLAS MLI 3.0 Part 4 (4.7) |
| Tool ID | ML-T07 |
| Tool Family | TF18 MLI challenge tools (1-cerebrum/4-frontal-lobe/tool-families.md) |
| Validation Requirements | New grader each time. Since 2026-12-31 (Kurt: "only 85 and above"): changes only the items the grader named, each fix noted, no restructuring; the frame check and release checks run again before the new grade (Part 2, 2.8 RETRY SCOPE). |
| Status | Active |
| Trigger | NOT_YET or a hard-gate fail |
| Overlaps With | ML-T06 |
| Parent Runtime | [ATLAS MLI 3.0](../../1-cerebrum/runtimes/system/mli/README.md) |
| Outputs | Revised answer |
| Function | Cerebellum — retry (2.8) |
| Inputs | Grader defects; answer |
