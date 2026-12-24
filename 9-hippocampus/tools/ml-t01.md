# ML-T01 Challenge Draw

<!-- RECORD:tool | one field per row; edit values only -->

| Field | Value |
| --- | --- |
| Tool Name | Challenge Draw |
| Restrictions | Picks the frame only; never writes the challenge. MODEL_PICK only when no code tool exists, and labelled. |
| What It Does | Draws a random frame for Kurt's challenge class with code (1-cerebrum/runtimes/system/mli/mli_pick.py): 3-6 fields, scale levels, dimensions, time frame, region, archetype, twist and level 4 or 5, with the method and seed shown. |
| Dependencies | ATLAS MLI 3.0 Part 4 (4.7) |
| Tool ID | ML-T01 |
| Tool Family | TF18 MLI challenge tools (1-cerebrum/4-frontal-lobe/tool-families.md) |
| Validation Requirements | Seed and method recorded with the results; draw re-runnable from the seed. |
| Status | Active |
| Trigger | Every new challenge; "MLI challenge", "MLI run now", "MLI seed [n]", each scheduled run |
| Overlaps With | ML-T02 (no-repeat guard) |
| Parent Runtime | [ATLAS MLI 3.0](../../1-cerebrum/runtimes/system/mli/README.md) |
| Outputs | Frame (JSON), method, seed shown, register row |
| Function | Frontal lobe — draw (E2) |
| Inputs | Optional seed (USER_SEED), optional level; the fingerprint register |
