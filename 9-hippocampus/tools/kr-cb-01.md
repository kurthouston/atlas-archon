# KR-CB-01 Define Controller

<!-- RECORD:tool | one field per row; edit values only -->

| Field | Value |
| --- | --- |
| Tool Name | Define Controller |
| Restrictions | Never fabricate a capability, permission, state, tool, result or version. UNKNOWN counts as not available. |
| What It Does | Keeps the objective, scope and limits; classifies each capability as AVAILABLE, RESTRICTED, UNKNOWN, UNAVAILABLE or N/A; puts correctness before speed; resolves equal-authority conflicts. |
| Dependencies | None |
| Tool ID | KR-CB-01 |
| Validation Requirements | Capability claims match what the host really has |
| Status | Unreviewed |
| Trigger | Every enquiry (kernel, always on) |
| Overlaps With | Conductor P5.3 capability check (Conductor rule stays; CBPR adds) |
| Parent Runtime | [CBPR 1.5-U](../../3-brain-stem/kernels/card-cbpr-1.5-u.md) |
| Outputs | Preserved mission; capability map |
| Function | CBPR Controller A: DEFINE (F01-F05) |
| Inputs | The enquiry; host capabilities |
| Notion record (backup) | https://www.notion.so/4326534054ea81b2a215cdd2583cefe0 |
| Last edited in Notion | 2026-12-10 |
