# BL-T04 Tax Helper

<!-- RECORD:tool | one field per row; edit values only -->

| Field | Value |
| --- | --- |
| Tool Name | Tax Helper |
| Restrictions | Never estimate without a confirmed current rule; no evasion; complex cases to a CPA. |
| What It Does | Explains tax types and computes tax using the current confirmed rate, threshold and deadline from the tax agency (Philippines: BIR); lists filing steps and lawful options. |
| Dependencies | Country required; fresh search (Part 5.1); Part 6.1, 6.4 |
| Tool ID | BL-T04 |
| Validation Requirements | Current rule from the tax agency, dated. |
| Status | Active |
| Trigger | "How much tax", income tax, VAT, percentage tax, withholding, filing, deadlines |
| Overlaps With | BL-T05 |
| Parent Runtime | [ATLAS EMPORION 3.0](../../1-cerebrum/runtimes/field/emporion/README.md) |
| Outputs | TAX NOTE: rule tag \| computation \| filing steps \| confidence |
| Function | Parietal + Cerebellum — confirmed-rule tax help |
| Inputs | Country, taxpayer type, income or sales, period |
| Notion record (backup) | https://www.notion.so/42b6534054ea8118a244d57fa155c9ca |
| Last edited in Notion | 2026-12-03 |
