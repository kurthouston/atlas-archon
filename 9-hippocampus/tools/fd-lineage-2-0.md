# FD-LINEAGE 2.0 Evidence Lineage Check

<!-- RECORD:tool | one field per row; edit values only -->

| Field | Value |
| --- | --- |
| Tool Name | Evidence Lineage Check |
| Restrictions | Correlated evidence never shown as independent confirmation |
| What It Does | Traces each source back to its underlying studies so the same study counted twice is not treated as two confirmations. |
| Dependencies | Dr. Meridian 3.0 Part 5 (P5.6) |
| Tool ID | FD-LINEAGE 2.0 |
| Tool Family | TF07 Evidence, sources and study appraisal (1-cerebrum/4-frontal-lobe/tool-families.md) |
| Validation Requirements | Same study through two sources counts once |
| Status | Active |
| Trigger | Any claim supported by more than one source |
| Overlaps With | FD-COMPARE 2.0, FD-STUDY 2.0 |
| Parent Runtime | [Dr. Meridian 3.1 RC1](../../1-cerebrum/runtimes/field/asklepion/subfields/dr-meridian/README.md) |
| Outputs | Independence state per source; effective independent count |
| Function | Check whether sources are truly independent |
| Inputs | Retrieved sources and their underlying studies |
