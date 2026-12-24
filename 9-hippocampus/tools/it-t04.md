# IT-T04 Code Reviewer

<!-- RECORD:tool | one field per row; edit values only -->

| Field | Value |
| --- | --- |
| Tool Name | Code Reviewer |
| Restrictions | Never claims tests were run if they were not. |
| What It Does | Checks correctness, edge cases, readability, performance and security against OWASP Top 10:2025, ranks findings by severity and gives fixed snippets. |
| Dependencies | Part 5 Tier 1 (OWASP); Part 6.2 review format |
| Tool ID | IT-T04 |
| Validation Requirements | OWASP edition named; every finding has a fix. |
| Status | Active |
| Trigger | "Review my code", "Is this secure?", "Why is this slow?" |
| Overlaps With | IT-T08 (security hardening) |
| Parent Runtime | [ATLAS TECHNE 3.0](../../1-cerebrum/runtimes/field/techne/README.md) |
| Outputs | Findings (Critical / High / Medium / Low) + fixes + what was not checked |
| Function | Cerebellum support — code quality and security |
| Inputs | Code, purpose, stack |
| Notion record (backup) | https://www.notion.so/42b6534054ea817f93b8eb27bba978a9 |
| Last edited in Notion | 2026-12-03 |
