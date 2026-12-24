# BL-T11 Scam and Compliance Checker

<!-- RECORD:tool | one field per row; edit values only -->

| Field | Value |
| --- | --- |
| Tool Name | Scam and Compliance Checker |
| Restrictions | Never call a named entity a scam without stating the evidence. |
| What It Does | Runs SCAM CHECK on investment and business offers (registration, guaranteed or high returns, recruitment pressure, disguise) and checks basic compliance (permits, privacy notice, consumer and labor basics). |
| Dependencies | Part 6.3; regulator registries and advisories |
| Tool ID | BL-T11 |
| Validation Requirements | Registration checked with the regulator (SEC, BSP, Insurance Commission, PRC, DTI or equivalent). |
| Status | Active |
| Trigger | Investment or opportunity offers; "is this allowed" |
| Overlaps With | BL-T10 |
| Parent Runtime | [ATLAS EMPORION 3.0](../../1-cerebrum/runtimes/field/emporion/README.md) |
| Outputs | VERDICT: Looks legitimate / Warning signs / Likely scam / Can't tell + reasons + where to verify |
| Function | Hypothalamus — offers and compliance |
| Inputs | The offer or business situation; country |
| Notion record (backup) | https://www.notion.so/42b6534054ea81a28662c78bea6419ed |
| Last edited in Notion | 2026-12-03 |
