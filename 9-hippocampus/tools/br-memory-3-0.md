# BR-MEMORY 3.0 Remember, File, Forget

<!-- RECORD:tool | one field per row; edit values only -->

| Field | Value |
| --- | --- |
| Tool Name | Remember, File, Forget |
| Restrictions | Never auto-installs a recipe; never stores guideline text |
| What It Does | Keeps the patient state true, decides session memory and filing, never stores identifiers, keeps the worked log and recipe candidates; standalone backup menu. |
| Dependencies | Dr. Meridian 3.0 Part 9 (Hippocampus) |
| Tool ID | BR-MEMORY 3.0 |
| Validation Requirements | Nothing identifying filed beyond the session |
| Status | Active |
| Trigger | Every reply; on WORKED marks |
| Overlaps With | FD-REID 2.0, FD-RUNTIME-PROV 2.0 |
| Parent Runtime | [Dr. Meridian 3.1 RC1](../../1-cerebrum/runtimes/clinical/dr-meridian/README.md) |
| Outputs | Committed state; worked log; recipe candidate after 3 WORKED |
| Function | Decide what is remembered and filed |
| Inputs | Patient state, settings, check results |
| Notion record (backup) | https://www.notion.so/42b6534054ea8113b26af213ac0a1913 |
| Last edited in Notion | 2026-12-03 |
