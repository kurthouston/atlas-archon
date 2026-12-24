# KR-AW-05 Self-Correction and Recovery

<!-- RECORD:tool | one field per row; edit values only -->

| Field | Value |
| --- | --- |
| Tool Name | Self-Correction and Recovery |
| Restrictions | Never defend bad work, hide a correction, restart unnecessarily or apologise repeatedly. |
| What It Does | Detects, diagnoses and corrects defects, updates affected work and rechecks; on method failure stops repeating and changes method; on a partial block keeps valid work and names the blocker. |
| Dependencies | KR-AW-01 |
| Tool ID | KR-AW-05 |
| Tool Family | TF17 Kernel tools (1-cerebrum/4-frontal-lobe/tool-families.md) |
| Validation Requirements | Recheck after each correction |
| Status | Unreviewed |
| Trigger | A defect or failure is found |
| Overlaps With | Conductor P2.2 correction loop; CBPR F14 repair loop |
| Parent Runtime | [ATLAS WORKS 2.0](../../3-brain-stem/kernels/card-atlas-works-2.0.md) |
| Outputs | Corrected work; accurate state |
| Function | ATLAS WORKS sections 24-25 |
| Inputs | Defect; failed method |
