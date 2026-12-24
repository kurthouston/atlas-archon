# ATLAS ARCHON

Universal Runtime Library and Autonomous Conductor, built on the "brains within a brain" model (Brain Standard 2.0).

This repository holds the **master text and full version history** of the Conductor, the Brain Standard, the 12 runtimes and the approved lessons (migration stage 1, 2026-12-24). The tables (RUNTIMES, TOOLS, RECIPES, ROUTING LOG) stay in Notion for now; links are in [notion-links.md](notion-links.md).

## AI reading this: reading map

1. Read `START-HERE/part1.txt` to `part9.txt`, in order, as ONE runtime: Conductor 4.1 Brain Edition. Follow its rules.
2. Use `START-HERE/master-index.md` and `START-HERE/recipe-index.md` to pick runtimes.
3. Open a runtime's folder in `runtimes/` only when it is picked: load `part1.txt` to `part9.txt` in order. Each folder's `card.md` is its short card.
4. Bring forward only the APPROVED lines in `lessons/LESSONS.md`.
5. Kernels (CBPR 1.5-U, ATLAS WORKS 2.0) are always on; see `kernels/`.
6. Log every enquiry in the Notion ROUTING LOG (see `notion-links.md`).

## Layout

| Folder | What it holds |
| --- | --- |
| `START-HERE/` | Conductor 4.1 (9 parts), Master Index, Recipe Index, Discovery Summary, access instructions |
| `brain-standard/` | Brain Standard 2.0: the nine parts and 13 sub-parts |
| `runtimes/` | 11 field runtimes (3.0 Brain Edition) and Dr. Meridian 3.1 RC1, 9 parts + card each |
| `kernels/` | CBPR 1.5-U and ATLAS WORKS 2.0 |
| `lessons/` | Lessons from the ROUTING LOG; only APPROVED ones guide routing |
| `tools/` | `check_atlas.py`, the automatic checks |

## House rules (from Conductor P3.8)

- Nothing changes without Kurt's yes. Changes go in as a pull request; Kurt approving it is the yes.
- Never delete a runtime or a version. Old versions live in this repository's history and tags.
- Every runtime ends with `INSTALL & ACTIVATE`.
- Every card's Card Source is "Auto-built by AI".
- Never edit the OUTREACH page in Notion.

## Automatic checks

Every change runs `tools/check_atlas.py` (GitHub Actions):

- all 9 parts are present;
- part 9 ends with INSTALL & ACTIVATE;
- no Tagalog word lists;
- new lines are at most 72 characters;
- no rule line is removed, unless the pull request carries the label `kurt-approved-removal`.

## Versions

Tag `v4.1-wave2` marks the starting point: Conductor 4.1, Brain Standard 2.0, runtimes 3.0 / Dr. Meridian 3.1 after Wave 2 and two rounds of fixes (graded 12 KEEP / 0 DROP). See [CHANGELOG.md](CHANGELOG.md).

How a change is made and approved: [HOW-CHANGES-WORK.md](HOW-CHANGES-WORK.md).

History and copies (stage 3): old versions in [archive/](archive/), table snapshots in [snapshots/](snapshots/), the HOW TO USE page in [pages/how-to-use.md](pages/how-to-use.md).
