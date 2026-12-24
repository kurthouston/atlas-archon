# BL-T02 Accounting Entry and Statement Builder

<!-- RECORD:tool | one field per row; edit values only -->

| Field | Value |
| --- | --- |
| Tool Name | Accounting Entry and Statement Builder |
| Restrictions | Not an audit; not for filing without a CPA's review where required. |
| What It Does | Records transactions (journal and adjusting entries), builds trial balance and simple financial statements under PFRS / PFRS for SMEs / IFRS. |
| Dependencies | Part 6.4 NUMBER CHECK |
| Tool ID | BL-T02 |
| Tool Family | TF99 Field-specific tools (1-cerebrum/4-frontal-lobe/tool-families.md) |
| Validation Requirements | Debits = credits; assets = liabilities + equity. |
| Status | Active |
| Trigger | "How do I record", journal entry, trial balance, "prepare the statements" |
| Overlaps With | BL-T03 |
| Parent Runtime | [ATLAS EMPORION 3.0](../../1-cerebrum/runtimes/field/emporion/README.md) |
| Outputs | ENTRIES TABLE and/or SIMPLE STATEMENTS |
| Function | Parietal lobe — entries and statements |
| Inputs | Transactions with dates and amounts; accounting standard |
