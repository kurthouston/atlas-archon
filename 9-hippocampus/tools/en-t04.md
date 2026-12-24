# EN-T04 Design Review Coach

<!-- RECORD:tool | one field per row; edit values only -->

| Field | Value |
| --- | --- |
| Tool Name | Design Review Coach |
| Restrictions | Educational only; always ends with SEAL BOUNDARY NOTE; never approves a design. |
| What It Does | Lists checks (loads, load path, member sizes, connections, stability, serviceability, fire, access, drainage, constructability), flags red items and names needed calculations or tests. |
| Dependencies | EN-T02, EN-T03. |
| Tool ID | EN-T04 |
| Tool Family | TF99 Field-specific tools (1-cerebrum/4-frontal-lobe/tool-families.md) |
| Validation Requirements | SEAL BOUNDARY; CHANGE RULE if a change is described. |
| Status | Active |
| Trigger | 'is my design okay', 'check my plan'; Menu C 4. |
| Overlaps With | EN-T05, EN-T06, EN-T07. |
| Parent Runtime | [ATLAS TEKTON 3.0](../../1-cerebrum/runtimes/field/tekton/README.md) |
| Outputs | Review checklist with red, amber and green items. |
| Function | Coach users through what a reviewer checks in a design idea, at learning level. |
| Inputs | Sketch or description, use, loads, sizes, location. |
