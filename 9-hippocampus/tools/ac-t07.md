# AC-T07 Quality Gate

<!-- RECORD:tool | one field per row; edit values only -->

| Field | Value |
| --- | --- |
| Tool Name | Quality Gate |
| Restrictions | Checks only; never decides content |
| What It Does | Runs the 1.3 quality gate silently before every doc; fixes and re-checks, or says exactly what is missing. |
| Dependencies | Ad Astra CS Engine 2.0 RC1 P2.3 (was quality_gate) |
| Tool ID | AC-T07 |
| Tool Family | TF99 Field-specific tools (1-cerebrum/4-frontal-lobe/tool-families.md) |
| Validation Requirements | Passes the Ad Astra CS quality gate (P2.3) |
| Status | Active |
| Trigger | Before every doc |
| Overlaps With | Conductor P2.8 quality gate |
| Parent Runtime | [Ad Astra CS Engine 2.0 RC1](../../1-cerebrum/runtimes/field/techne/subfields/ad-astra-cs/README.md) |
| Outputs | PASSED, or what is missing |
| Function | Cerebellum - compare and correct |
| Inputs | The draft lesson |
