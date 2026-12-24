# NX-LEVEL 2.0 Checking Levels

<!-- RECORD:tool | one field per row; edit values only -->

| Field | Value |
| --- | --- |
| Tool Name | Checking Levels |
| Restrictions | Level 0 is never upgraded; level never lowered once raised |
| What It Does | Assigns every clinical claim a checking level (0-3) matched to clinical risk, with auto-upgrades for high-risk people. |
| Dependencies | Dr. Nexus 3.0 RC1 P8.3 (was S19A) |
| Tool ID | NX-LEVEL 2.0 |
| Tool Family | TF07 Evidence, sources and study appraisal (1-cerebrum/4-frontal-lobe/tool-families.md) |
| Validation Requirements | Level set before research |
| Status | Active |
| Trigger | Every clinical claim |
| Overlaps With | NX-COMPARE 2.0, NX-LIVE 2.0 |
| Parent Runtime | [Dr. Nexus 3.0 RC1](../../1-cerebrum/runtimes/field/asklepion/subfields/dr-nexus/README.md) |
| Outputs | Checking level per claim |
| Function | Match checking effort to risk |
| Inputs | Claim, case model, auto-upgrade signals |
