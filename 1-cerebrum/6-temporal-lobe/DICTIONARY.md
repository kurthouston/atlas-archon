# Dictionary

The words used in ATLAS ARCHON, in plain language.

| Word | Meaning |
| --- | --- |
| ATLAS ARCHON | The whole system: a library of AI runtimes plus the Conductor that runs them. |
| Conductor | The big brain. Its rules decide how every question is handled. Also called START HERE. |
| START HERE | The Conductor's nine parts, in `1-cerebrum/conductor/`. |
| Runtime | A small brain: a set of AI instructions for one field, like science (PHYSIS) or health (ASKLEPION). |
| Brain Edition | A runtime built in the nine brain parts, in Kurt's order. Every runtime here is one. |
| Nine brain parts | Cerebrum, Cerebellum, Brain stem, Frontal lobe, Parietal lobe, Temporal lobe, Occipital lobe, Hypothalamus, Hippocampus. Each does one job. |
| Brain Standard | The checklist of the nine parts and their sub-parts that every runtime must follow. |
| Kernel | Always-on base rules under every answer (CBPR 1.5-U and ATLAS WORKS 2.0). They add rules but never change the Conductor. |
| Card | A runtime's short description: what it does, when to use it, when not to. It is the `README.md` in each runtime folder. |
| Tool | One job a runtime can do, like a unit checker or a lesson planner. Listed in `9-hippocampus/tools/`. |
| Recipe | A proven mix of runtimes and tools for a kind of question that comes up again. |
| Routing log | The record of every question handled: which runtimes were used, what was predicted, what happened. Kept as GitHub Issues. |
| Inbox | Where new runtimes are pasted before they are filed. A GitHub Issues form. |
| Lesson | A pattern learned from past answers. Only lessons Kurt approved are used. |
| Lead / support runtime | The lead runs the answer; supports add their parts. |
| Effort dial | How deep an answer goes (low, normal, high). |
| RC | Release candidate: working and tested, still being improved. |
| Archive | Old versions, kept for history and never used. |
| Repository (repo) | The GitHub folder holding everything. |
| Pull request (PR) | A proposed change waiting for Kurt's yes. Nothing changes until it is added. |
| Issue (ticket) | A GitHub note with labels. Used for the routing log and the inbox. |
| Checks | Automatic tests GitHub runs on every change. |
| Health page | One page showing green or red for every part. |
| Quality gate | The checks an important answer must pass: five hard gates and a score of at least 85 (90 for health, legal and money). Challenges pass at 80 (Kurt, 2027-01-01). |
| Retry | Fixing only what failed and checking again, at most twice. |
| Grader | A fresh helper that checks an answer without having seen how it was written. |
| Shadow mode | The system checks, retries and works out lessons, but adopts nothing on its own. Planned for 10 graded challenges; skipped, because Kurt switched to AUTO on 2026-12-24. |
| Auto mode | The system adopts and retires lessons itself after blind tests. Rules, runtimes and safety still need Kurt's yes. |
| Trial | A blind test of a lesson: the same tests run with and without it. |
| Tag | A saved point in history, like v4.1-stage3, that can always be brought back. |
| MLI | ATLAS MLI, the challenge runtime: it makes, solves and grades deep strategic challenges so ATLAS ARCHON can learn. |
| MLI run | One full challenge cycle: draw, build, solve, grade, retry if needed, record results and lessons. |
| Fingerprint | A short code for a challenge's make-up (fields, levels, time, region, problem type). Kept so no challenge repeats. It is not the challenge itself. |
| Seed | The number that starts the random draw. Shown so the draw can be checked. |
| Scheduled task | A run that starts by itself at the times Kurt sets, for example the MLI challenge run 3 times a month at 12:00 am Manila (10th, 20th and last day). |
| Brain layout | How the folders are arranged: like a brain, with the four lobes inside the cerebrum and each file in the part whose job it does. |
| Compatibility matrix | A table of every pair of runtimes, saying whether they fit together and which one leads for what. |
| Common gate scale | One shared safety scale (GREEN, YELLOW, AMBER, RED, EMERGENCY) so different runtimes' safety levels can be combined. Real danger covers the whole answer; otherwise each part of the answer takes the level of the expert it belongs to (part by part, P1.6C). |
| Safety floor | Real danger (emergency, poison, self-harm, violence, a child at risk) that puts the whole answer in emergency mode. It is never lowered. |
| Safety handshake | When one expert warns about a part, the other experts add their own safety tip to it, once each. |
| Tool family | Tools from different runtimes that do the same kind of job. In each answer one of them leads, so the job is not done twice. |
| Hard Rule 3 | Compatible by build: anything new (runtime, tool, recipe, lesson) must fit every other part and every other rule before it is filed or adopted. Automatic checks enforce it. |
| Main field runtime | A runtime for one whole field of study (ISCED 00 to 10), such as ATLAS ASKLEPION for health and welfare. Its card lists popular fields it covers. |
| Sub-field runtime | A runtime for a narrower field inside a main field, filed inside that main field's folder. Example: Dr. Meridian (family medicine) under ATLAS ASKLEPION. |
| Popular fields | Well-known fields of study a main field runtime covers, in plain words, such as nursing or pharmacy for ASKLEPION. |
| Sub-field watch | The lights (demand, struggle, own rules, lasting; plus real, for discovered ones) that decide when a narrow field is ready for its own sub-field runtime. All must be green; then ATLAS ARCHON builds, tests and asks Kurt yes or no. |
| Real-world sub-field | A sub-field that really exists on the official list of fields of study, such as nursing. Kept in `subfields/`. |
| Discovered sub-field | A topic ATLAS ARCHON noticed itself that is not on the official list, such as drone crop spraying. Kept in `discovered/`, apart from real-world ones, and built only after independent sources prove it is real. |
| English Name | The plain-English name of a runtime, shown first everywhere, for example "Health and Welfare" for ATLAS ASKLEPION. |
| ATLAS | The family name of the runtimes: Atlas is the ancient Greek giant who holds up the sky. |
| Light scan | The quick start-up check: compare the runtime folders with the Master Index and count open tickets. A full scan of every file runs only when something differs or on /scan. |
| Answer first | A question asked together with "Atlas Archon" is answered straight away with the default settings; the settings menu comes after, as one line. |
| Slot is called | A SUPPORT runtime waits until the answer reaches the part it owns; then its slot is called and it adds that part (one-winner gate, P4.12). Its safety part is never held: it loads at selection. |
| Load message | The one line a runtime shows the first time it is used in a session: its name and what it does. |
| Growth Engine | How Atlas Archon grows its own architecture and engineering: four lights, ten signals, a change ladder, mergers, proof and pace (Hard Rule 5; 4-frontal-lobe/GROWTH-RULES.md). |
| Growth light | One of four plain lights (Quality, Reach, Learning, Build) on the GROWTH page: GREEN, AMBER or RED, never a score. |
| Growth signal | A count from the records that crosses its line (S0 to S10) and opens a growth proposal. |
| GR number | The ID of one growth proposal (GR-001 ...), tracked in the growth register from notice to watch. |
| Change ladder | The seven levels of change, L0 fact fix to L6 concept; the higher the level, the more proof it needs. |
| Merger | Two things that do the same job combined into one (runtimes, tools, families, recipes, lessons, rules, pages), keeping every rule and the stricter safety rule. |
| Growth card | The one-page before-and-after summary shown with every growth proposal, ending with a yes-or-no question for Kurt. |
| Watch | The 30 days after a merge when grades and safety are compared; a drop prepares an undo. |
