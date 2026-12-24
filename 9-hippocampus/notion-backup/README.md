# Table snapshots

Snapshots (in `snapshots/`) of the four Notion tables, taken 2026-12-24 (stage 3). **The live tables stay in Notion**; these files are snapshots for history and backup.

| File | Notion table | Rows |
| --- | --- | --- |
| runtimes.csv | RUNTIMES | 25 |
| tools.csv | TOOLS | 162 |
| recipes.csv | RECIPES | 15 |
| routing-log.csv | ROUTING LOG | 40 |

Notes:
- One row per record, one column per table field, plus the Notion page id and when it was last edited.
- Links to other records (relations) are shown as Notion page ids.
- RUNTIMES records also hold a reference copy of each runtime's text in their page body; that text is not repeated here (the master text is in `1-cerebrum/runtimes/`).
- Some text fields can hold several lines, so a few rows run over more than one line in a plain text view; spreadsheet apps read them correctly.
- Refreshed by Claude after changes to the tables, through a pull request like any other change.
