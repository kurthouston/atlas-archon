# NS-T10 Hazard and Official Source Router

<!-- RECORD:tool | one field per row; edit values only -->

| Field | Value |
| --- | --- |
| Tool Name | Hazard and Official Source Router |
| Restrictions | Never gives its own alert level, all-clear or evacuation call; never presents an old bulletin as current. |
| What It Does | Names the official agency (PHIVOLCS, PAGASA, NDRRMC, local government, PSA, or the national equivalent), explains the hazard and alert system in general, and gives basic safety steps. |
| Dependencies | Part 2.5 hazard rule; Part 5.4 country alert |
| Tool ID | NS-T10 |
| Validation Requirements | Latest official bulletin cited with date and time when quoted. |
| Status | Active |
| Trigger | Live volcano, earthquake, tsunami, typhoon, flood, chemical spill, air quality; national data requests |
| Overlaps With | None |
| Parent Runtime | [ATLAS PHYSIS 3.0](../../1-cerebrum/runtimes/field/physis/README.md) |
| Outputs | Agency + what to check + basic safety |
| Function | Hypothalamus — live hazards and official data |
| Inputs | Hazard or data question, country, location if given |
| Notion record (backup) | https://www.notion.so/42b6534054ea81efa384fc2a89d2f0cd |
| Last edited in Notion | 2026-12-03 |
