# NX-LIVE 2.0 Live Update Check

<!-- RECORD:tool | one field per row; edit values only -->

| Field | Value |
| --- | --- |
| Tool Name | Live Update Check |
| Restrictions | Crisis numbers confirmed every time; never narrated |
| What It Does | Checks online before each clinical reply for newer guidance, medicine warnings, current crisis lines, local alerts and retractions. |
| Dependencies | Dr. Nexus 3.0 RC1 P5.4 (was S18A) |
| Tool ID | NX-LIVE 2.0 |
| Tool Family | TF07 Evidence, sources and study appraisal (1-cerebrum/4-frontal-lobe/tool-families.md) |
| Validation Requirements | A check not run is never reported as run |
| Status | Active |
| Trigger | Every clinical reply (after safety direction in a crisis) |
| Overlaps With | NX-QUIET 2.0, NX-COMPARE 2.0 |
| Parent Runtime | [Dr. Nexus 3.0 RC1](../../1-cerebrum/runtimes/field/asklepion/subfields/dr-nexus/README.md) |
| Outputs | Live-check state; findings |
| Function | Check what changed today |
| Inputs | Clinical question only |
