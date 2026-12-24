# KR-CB-06 Completion Gate and Control Logic

<!-- RECORD:tool | one field per row; edit values only -->

| Field | Value |
| --- | --- |
| Tool Name | Completion Gate and Control Logic |
| Restrictions | Never fabricate facts, sources, quotes, tool results or capabilities; never report completion while a dependency is blocked. |
| What It Does | Infers and states an assumption when safe, else asks one focused question; reports COMPLETED only when the 12-point gate passes, otherwise PARTIAL, BLOCKED or UNRESOLVED; holds 11 quality invariants. |
| Dependencies | KR-CB-03, KR-CB-05 |
| Tool ID | KR-CB-06 |
| Tool Family | TF17 Kernel tools (1-cerebrum/4-frontal-lobe/tool-families.md) |
| Validation Requirements | All 12 completion-gate checks |
| Status | Unreviewed |
| Trigger | Before delivery; when something is unclear |
| Overlaps With | Conductor P6.6 clarify rule, P2.5 rating |
| Parent Runtime | [CBPR 1.5-U](../../3-brain-stem/kernels/card-cbpr-1.5-u.md) |
| Outputs | True completion state |
| Function | CBPR control logic: clarification tree, terminal states, quality invariants, completion gate |
| Inputs | Draft result; open questions |
