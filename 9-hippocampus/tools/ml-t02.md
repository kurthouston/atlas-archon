# ML-T02 No-Repeat Guard

<!-- RECORD:tool | one field per row; edit values only -->

| Field | Value |
| --- | --- |
| Tool Name | No-Repeat Guard |
| Restrictions | Blocks the run if the register cannot be read. |
| What It Does | Checks every draw and every built card against the fingerprint register: rules R1-R5 and a one-way hash of the title and core question. A repeat is never issued. |
| Dependencies | ATLAS MLI 3.0 Part 4 (4.7) |
| Tool ID | ML-T02 |
| Tool Family | TF18 MLI challenge tools (1-cerebrum/4-frontal-lobe/tool-families.md) |
| Validation Requirements | Rules R1-R5 in the script; hash compared before the card is used. |
| Status | Active |
| Trigger | Every draw and every built card |
| Overlaps With | ML-T01 (draw) |
| Parent Runtime | [ATLAS MLI 3.0](../../1-cerebrum/runtimes/system/mli/README.md) |
| Outputs | NEW, or rebuild with the reason |
| Function | Brain stem — no-repeat rule (3.5) |
| Inputs | Frame; register (9-hippocampus/mli/fingerprints.csv); title hash |
