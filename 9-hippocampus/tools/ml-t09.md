# ML-T09 Schedule Keeper

<!-- RECORD:tool | one field per row; edit values only -->

| Field | Value |
| --- | --- |
| Tool Name | Schedule Keeper |
| Restrictions | Acts only on Kurt's command; Kurt approves each scheduled task on a card. |
| What It Does | Acts on Kurt's MLI schedule commands: creates, pauses, resumes or removes the scheduled task, and updates the schedule record. |
| Dependencies | ATLAS MLI 3.0 Part 4 (4.7) |
| Tool ID | ML-T09 |
| Tool Family | TF18 MLI challenge tools (1-cerebrum/4-frontal-lobe/tool-families.md) |
| Validation Requirements | Change checked with the task list before it is reported. |
| Status | Active |
| Trigger | "MLI schedule", "MLI pause", "MLI resume", "MLI stop", "MLI status" |
| Overlaps With | Conductor P9.13 |
| Parent Runtime | [ATLAS MLI 3.0](../../1-cerebrum/runtimes/system/mli/README.md) |
| Outputs | Scheduled task changed; schedule record updated |
| Function | Hypothalamus — set targets (schedule) |
| Inputs | Kurt's command |
