# Automatic scripts

| Script | What it does | When it runs |
| --- | --- | --- |
| `check_atlas.py` | Structure, no lost rules, compatibility (Hard Rule 3), tool families | Every change (GitHub checks) |
| `brain_check.py` | Is the whole system still built like a brain? Nine parts and 13 sub-parts in Kurt's words, one path of thought, every file and script in its part, no dead nerve, a guard for each concept point | Every change (via check_atlas and the health page); self-test on every change |
| `build_pages.py` | Rebuilds the readable tables and the health page, fills in the live numbers on the help pages; checks links | Every change (GitHub checks) |
| `checkup.py` | The monthly check-up: eight health signs, fixes wrong counts, proposes design changes (Conductor P9.16) | First MLI run of each month; self-test on every change |
| `growth.py` | The Growth Engine's four lights and ten signals; writes 3-brain-stem/GROWTH.md; `--issues/--actions/--prs` measure outside data (Hard Rule 5, Conductor P4.14) | Page on every change (via build_pages); measurement every MLI run; self-test on every change |
| `truth.py` | Phase 1 "tell the truth" (Conductor P2.10): lessons counted both ways, the cause of each returned mistake, how much graders differ, the locked fixed test set; `compare A B` says if a new version wins | Every change (via check_atlas and build_pages); `compare` before a bigger change is kept |
| `top_lessons.py` | Phase 3 "think better" (Conductor P9.6): picks the lessons that fit a task, the ones whose mistake keeps returning first | Every challenge; any plan or decision; self-test on every change |
| `case_file.py` | Keeps every test and challenge in its case file (ATLAS MLI 3.6), starts the review of a low score and looks back at older ones | Every challenge, fixed test and experiment; record check on every change (via check_atlas) |
| `helper_plan.py` | Fewer helpers (ATLAS MLI 2.18): says YES or NO before every helper of a challenge run, and counts them | Every challenge, before every helper; self-test on every change |
| `run_sheet.py` | Done from A to Z (ATLAS MLI 2.17): lists the 18 steps of a challenge run and refuses "finished" while one is open without a real reason | Every challenge, at the start and before the final message; self-test on every change |
| `facts.py` | Phase 4 (Conductor P9.16): every law and hotline in the rules has a last check, a source and a next check; lists what is due | Registry check on every change (via check_atlas); `due 6` every challenge run |
| `text_filter.py` | Phase 4 (Conductor P5.4, P9.16): stops saved text that gives orders, hides characters or holds a secret, until Kurt says yes | Every change (via check_atlas); by hand before text from others is saved |
| `experiment.py` | Phase 4 (Conductor P2.10 EXPERIMENTS): the change is frozen first, then two unseen rounds, then code decides | Every experiment; record check on every change (via check_atlas) |
| `load_map.py` | Phase 2 "make the brain lighter" (Conductor P1.13): every special-job rule is on the load map and stored once, no safety rule leaves the always-read parts, and those parts stay under their word limit | Every change (via check_atlas) |
| `live_settings.py` | Phase 2 (Conductor P3.8 rule 17): one live value per setting; fails when two pages disagree. Writes `8-hypothalamus/LIVE-SETTINGS.md` | Every change (via check_atlas and build_pages) |
| `shared_rules.py` | One master copy of rule lines repeated in 3+ parts: `--build`, `--sync`, `--check` | Drift check on every change; `--build` at each check-up |
| `subfield_watch.py` | The four-sign watch for new sub-field runtimes (Conductor P9.14) | Every MLI run; self-test on every change |
| `../../1-cerebrum/runtimes/system/mli/mli_pick.py` | Draws each MLI challenge at random, never repeated | Every MLI run |
| `notion_map.py` | Rebuilds the read-only Notion map: every page as hierarchy trees, from this GitHub version, with every file listed, then reads every page back to prove it; `--check` fails if anything would be missing | Every change to main, every ticket or pull request opened or closed, and once a day (workflow "Update the Notion map"); `--check` on every change |

## Notion map: one-time setup (Kurt)

The map updates itself within a few minutes of every change, once GitHub has a Notion key:

1. Open **notion.so/profile/integrations** (or Settings → Connections → Develop or manage integrations) and click **New integration**. Name it `Atlas Archon map`, pick your workspace, type **Internal**, and save. Copy the **Internal Integration Secret**.
2. In Notion, open the **ATLAS ARCHON** page → **•••** (top right) → **Connections** → add **Atlas Archon map**.
3. In GitHub, open the repository → **Settings** → **Secrets and variables** → **Actions** → **New repository secret**. Name: `NOTION_TOKEN`. Paste the secret. Save.

Never paste the secret into a chat. Until step 3 is done, the job turns red and changes nothing.

The map only writes inside the ATLAS ARCHON page. It never deletes a page or database; it only replaces the text of the map pages it owns. Optional: the repository variable `NOTION_MAP_ROOT` can point it at a different root page.
