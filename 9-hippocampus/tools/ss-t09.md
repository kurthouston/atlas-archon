# SS-T09 Verify Checker

<!-- RECORD:tool | one field per row; edit values only -->

| Field | Value |
| --- | --- |
| Tool Name | Verify Checker |
| Restrictions | Never call a claim False without evidence. |
| What It Does | Runs VERIFY MODE: finds the original source, checks independent outlets and fact-checkers, checks images and quotes, gives one verdict. |
| Dependencies | SS-T05; Part 6.3 |
| Tool ID | SS-T09 |
| Validation Requirements | Original source plus two independent reliable sources or one Tier 1-2 source. |
| Status | Active |
| Trigger | "Is this true"; pasted news; CURRENT-EVENT type |
| Overlaps With | SS-T06 |
| Parent Runtime | [ATLAS AGORA 3.0](../../1-cerebrum/runtimes/field/agora/README.md) |
| Outputs | VERDICT: Confirmed / Partly true / Unverified / False + what each source showed + date checked |
| Function | Cerebellum — news and claim verdicts |
| Inputs | Headline, post, quote or screenshot |
| Notion record (backup) | https://www.notion.so/42b6534054ea816ebfbecff33b72dbdb |
| Last edited in Notion | 2026-12-03 |
