# FD-RUNTIME-PROV 2.0 Runtime Provenance Record

<!-- RECORD:tool | one field per row; edit values only -->

| Field | Value |
| --- | --- |
| Tool Name | Runtime Provenance Record |
| Restrictions | Old advice is not treated as current just because Dr. Meridian gave it |
| What It Does | Binds each consequential output to runtime version, evidence date, live-check state, host and settings. |
| Dependencies | Dr. Meridian 3.0 Part 9 (P9.6) |
| Tool ID | FD-RUNTIME-PROV 2.0 |
| Tool Family | TF16 Brain-part tools (Dr. Meridian) (1-cerebrum/4-frontal-lobe/tool-families.md) |
| Validation Requirements | Output recoverable with its versions |
| Status | Active |
| Trigger | Every consequential output |
| Overlaps With | BR-MEMORY 3.0 |
| Parent Runtime | [Dr. Meridian 3.1 RC1](../../1-cerebrum/runtimes/field/asklepion/subfields/dr-meridian/README.md) |
| Outputs | Runtime record; revalidation flag on version mismatch |
| Function | Make every output traceable |
| Inputs | Runtime, model, tool, evidence and patient-state versions |
