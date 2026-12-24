# AC-T02 Calendar Counter

<!-- RECORD:tool | one field per row; edit values only -->

| Field | Value |
| --- | --- |
| Tool Name | Calendar Counter |
| Restrictions | Count day by day; never estimate |
| What It Does | Counts the school day from Day 1, skipping weekends and breaks, day by day; never estimates. |
| Dependencies | Ad Astra CS Engine 2.0 RC1 P8.3 (was calendar) |
| Tool ID | AC-T02 |
| Tool Family | TF99 Field-specific tools (1-cerebrum/4-frontal-lobe/tool-families.md) |
| Validation Requirements | Passes the Ad Astra CS quality gate (P2.3) |
| Status | Active |
| Trigger | Every date or day command, break and start |
| Overlaps With | None |
| Parent Runtime | [Ad Astra CS Engine 2.0 RC1](../../1-cerebrum/runtimes/field/techne/subfields/ad-astra-cs/README.md) |
| Outputs | Day number, weekday and full date, or the no-class line |
| Function | Hypothalamus - the program clock |
| Inputs | A date or day number; breaks set |
