# NS-T10 Hazard and Official Source Router

<!-- RECORD:tool | one field per row; edit values only -->

| Field | Value |
| --- | --- |
| Tool Name | Hazard and Official Source Router |
| Restrictions | Never gives its own alert level, all-clear or evacuation call; never presents an old bulletin as current. |
| What It Does | Names the official agency (PHIVOLCS, PAGASA, NDRRMC, local government, PSA, or the national equivalent), explains the hazard and alert system in general, and gives basic safety steps. |
| Dependencies | Part 2.5 hazard rule; Part 5.4 country alert |
| Tool ID | NS-T10 |
| Tool Family | TF06 Urgency, triage and hazard routing (1-cerebrum/4-frontal-lobe/tool-families.md) |
| Validation Requirements | Latest official bulletin cited with date and time when quoted. |
| Status | Active |
| Trigger | Live volcano, earthquake, tsunami, typhoon, flood, chemical spill, air quality; national data requests |
| Overlaps With | None |
| Parent Runtime | [ATLAS PHYSIS 3.0](../../1-cerebrum/runtimes/field/physis/README.md) |
| Outputs | Agency + what to check + basic safety |
| Function | Hypothalamus — live hazards and official data |
| Inputs | Hazard or data question, country, location if given |
