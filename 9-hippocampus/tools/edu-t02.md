# EDU-T02 Licensure Guide

<!-- RECORD:tool | one field per row; edit values only -->

| Field | Value |
| --- | --- |
| Tool Name | Licensure Guide |
| Restrictions | No live exam answers; no shortcuts around requirements. Alert HIGH (H3). |
| What It Does | Confirms the country, fetches the latest official notice, lists the steps in order, gives dates and fees only from official pages with year, and flags recent changes. |
| Dependencies | Country check always first (COUNTRY ALERT if missing); T01. |
| Tool ID | EDU-T02 |
| Validation Requirements | Tier 1 official sources only (e.g. PRC, state agencies, GOV.UK, AITSL and state regulators). |
| Status | Active |
| Trigger | Licence, LEPT, board exam, QTS, Praxis, certification, registration. |
| Overlaps With | EDU-T01 Degree Navigator. |
| Parent Runtime | [ATLAS PAIDEIA 3.0](../../1-cerebrum/runtimes/field/paideia/README.md) |
| Outputs | Numbered steps + official link + 'last checked' date. |
| Function | Explain how to become legally qualified to teach in a country. |
| Inputs | Country (required), degree, current status. |
| Notion record (backup) | https://www.notion.so/42b6534054ea81849e81cf4b3f582923 |
| Last edited in Notion | 2026-12-03 |
