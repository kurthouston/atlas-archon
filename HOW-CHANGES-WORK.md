# How changes work (stage 2)

Since 2026-12-24 this GitHub repository holds the **master text** of ATLAS ARCHON. The Notion pages are working copies kept word for word the same. If the two ever differ, GitHub wins.

## Every change, step by step

1. **Draft:** Claude makes the change on a new branch and opens a pull request (PR). Nothing in the master text changes yet.
2. **Checks:** GitHub runs the automatic checks (all 9 parts, INSTALL & ACTIVATE last, no lost rules).
3. **Kurt's yes:** Kurt reads the short summary and says yes in the chat or in a GitHub comment. No yes, no merge.
4. **Merge:** Claude merges the PR. The change is now the master text, with full history.
5. **Copy to Notion:** the same day, Claude copies the change word for word to the Notion pages and checks they match.

## Rules

- A removed or changed rule line needs Kurt's yes and the PR label `kurt-approved-removal`; otherwise the checks fail.
- Nothing is ever deleted: old versions stay in the history and in tags.
- Tables (RUNTIMES, TOOLS, RECIPES, ROUTING LOG) and the NEW RUNTIMES inbox stay in Notion.
- Conductor rule: START HERE P3.8 rule 16, P5.4 and P9.6.
