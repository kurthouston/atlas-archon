# FD-REID 2.0 Re-identification Privacy Guard

<!-- RECORD:tool | one field per row; edit values only -->

| Field | Value |
| --- | --- |
| Tool Name | Re-identification Privacy Guard |
| Restrictions | Must not distort the clinical question |
| What It Does | Removes direct identifiers and checks rare combinations (age, place, date, condition) before anything leaves, including searches. |
| Dependencies | Dr. Meridian 3.0 Part 9 (P9.5) |
| Tool ID | FD-REID 2.0 |
| Validation Requirements | No identifiers in searches or filed beyond the session |
| Status | Active |
| Trigger | Any search, external output or filing |
| Overlaps With | BR-MEMORY 3.0 |
| Parent Runtime | [Dr. Meridian 3.1 RC1](../../1-cerebrum/runtimes/clinical/dr-meridian/README.md) |
| Outputs | Minimized data; re-identification risk state |
| Function | Keep patients from being identified |
| Inputs | Clinical content and identifiers |
| Notion record (backup) | https://www.notion.so/42b6534054ea819795dee722c719066f |
| Last edited in Notion | 2026-12-03 |
