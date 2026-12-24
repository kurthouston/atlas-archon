# AC-T06 Progress and Doc Keeper

<!-- RECORD:tool | one field per row; edit values only -->

| Field | Value |
| --- | --- |
| Tool Name | Progress and Doc Keeper |
| Restrictions | Never reports a day done without its real doc; never creates duplicates |
| What It Does | Reads Drive for done days, blocks duplicates, creates the Google Doc in the Ad Astra CS folder, then opens and checks it. |
| Dependencies | Ad Astra CS Engine 2.0 RC1 P5.4, P9.6 (was progress_tracking, google_doc) |
| Tool ID | AC-T06 |
| Tool Family | TF99 Field-specific tools (1-cerebrum/4-frontal-lobe/tool-families.md) |
| Validation Requirements | Passes the Ad Astra CS quality gate (P2.3) |
| Status | Active |
| Trigger | Every command |
| Overlaps With | None |
| Parent Runtime | [Ad Astra CS Engine 2.0 RC1](../../1-cerebrum/runtimes/field/techne/subfields/ad-astra-cs/README.md) |
| Outputs | Done, next and missing days; the checked doc link |
| Function | Parietal lobe and hippocampus - progress and filing |
| Inputs | The Ad Astra CS Drive folder |
