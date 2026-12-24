# Monthly check-up

Last check-up: 2026-12-25

Atlas Archon's own health (Conductor P9.16). Made by `2-cerebellum/scripts/checkup.py`, then read and acted on by the MLI run: simple facts are fixed on their own; every design change waits for Kurt's yes ([Waiting for Kurt](../9-hippocampus/waiting-for-kurt.md)). Nothing may change the locked concept ([CONCEPT.md](../1-cerebrum/conductor/CONCEPT.md)).

| # | Sign | State | Found |
| --- | --- | --- | --- |
| 1 | Concept kept | OK | 0 problem(s) |
| 2 | Too big or tangled | NEEDS ATTENTION | 1 over 600 lines; 0 grew 20%+; 0 heavily patched sections |
| 3 | Copies that drift | NEEDS ATTENTION | 263 copied lines; 0 out-of-date counts |
| 4 | Rules that may clash | OK | 0 |
| 5 | Repeat process mistakes | OK | 0 |
| 6 | Strain | measured | ci_pr_runs 29, ci_pr_fail_share 0.17, notion_map_failures 0 |
| 7 | Weak spots | listed | 7 |
| 8 | Map and links | OK | 0 broken links |

## Fixed on their own (facts only)

- Nothing.

## Proposals for Kurt (yes or no each)

1. Split or tighten 1-cerebrum/conductor/part-1-cerebrum.txt (784 lines, limit 600), keeping every rule (Hard Rule 2).
2. 263 rule lines are copied word for word in 3+ files: keep one master copy and point to it.

## Details

- too big: 1-cerebrum/conductor/part-1-cerebrum.txt (784 lines)
- big but kept word for word from Kurt's source (not proposed): 1-cerebrum/runtimes/field/asklepion/subfields/dr-nexus/part-1-cerebrum.txt (714 lines)
- big but kept word for word from Kurt's source (not proposed): 1-cerebrum/runtimes/field/asklepion/subfields/dr-nexus/part-5-parietal-lobe.txt (826 lines)
- copied (13 files): "PART 8 OF 9 - HYPOTHALAMUS (internal balance)"
- copied (13 files): "Required Capabilities | Web search; File and image reading"
- copied (12 files): "Local words, slang and short forms are confirmed, never guessed."
- copied (12 files): "5 Recap - 6 Runtimes - 7 Simpler - 8 Deeper - 9 More practical - 0 Settings"
- copied (12 files): "Activate only after Part 9 (INSTALL & ACTIVATE)."
- copied (11 files): "Each step uses only what the step before it found."
- copied (11 files): "A field missing from the packet: use the default and say so in"
- copied (11 files): "Two correction rounds at most. A gap left after that is named in the"
- copied (11 files): "A safety gap (Part 3) is never released unfixed."
- copied (11 files): "An emergency line is never held for a check: check after, correct at"
- copied (11 files): "Keeps every rule in this part running on every message, at any"
- copied (11 files): "This runtime keeps no Tagalog or Filipino word list (2026-12-24)."
- copied (11 files): "1 QUALITY ....... CLEAR / PARTLY CLEAR (say which part) / UNCLEAR"
- copied (11 files): "Standalone or missing: set it yourself with this guide:"
- copied (10 files): "Higher effort = more checking, more sources, stronger verification."
- weak spot: build_pages.py has no self-test (covered only by the checks that run it)
- weak spot: notion_map.py has no self-test (covered only by the checks that run it)
- weak spot: check_atlas.py has no self-test (covered only by the checks that run it)
- weak spot: single connection: GitHub repository kurthouston/atlas-archon (master copy)
- weak spot: single connection: NOTION_TOKEN secret (map job only)
- weak spot: single connection: Composio GitHub connection (tags, labels and branch deletion from chat sessions)
- weak spot: single connection: Scheduled task trig_01MXhEavHtPLovSgL9QaFKS6 (MLI runs)
