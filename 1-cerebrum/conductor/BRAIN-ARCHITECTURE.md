# Brain architecture: how the brain concept is built

Kurt, 2026-12-31 22:45: "SCAN AND ANALYZE GITHUB ATLAS ARCHON AND MAKE SURE IT IS ARCHITECED AND ENGINEERED IN THE BRAIN CONCEPT."

The concept itself is in [CONCEPT.md](CONCEPT.md) and does not change here. This page shows where each piece of it is built, and what keeps it that way. `2-cerebellum/scripts/brain_check.py` reads this page on every change and fails when the real system no longer fits.

## The nine parts and their sub-parts

The Conductor (big brain) and every runtime (small brain) have the same nine parts, with Kurt's own words for each job.

| Part | Job, like in the brain | Sub-parts | In the Conductor | Folder |
| --- | --- | --- | --- | --- |
| 1 Cerebrum | Thinks and holds the lobes | 1a Cerebral cortex hosts the runtimes; 1b Corpus callosum carries messages | P1.5, P1.6, P1.6A, P1.12 | `1-cerebrum/` |
| 2 Cerebellum | Predicts, compares, corrects | none | P2.2, P2.7, P2.8, P2.10 | `2-cerebellum/` |
| 3 Brain stem | Always on: safety, learning signal, alarm | 3a Reticular formation; 3b Midbrain dopamine centre; 3c Locus coeruleus | P3.3, P3.10, P3.11 | `3-brain-stem/` |
| 4 Frontal lobe | The only part that decides | 4a Prefrontal cortex; 4b Basal ganglia; 4c Anterior cingulate | P4.1 to P4.13 | `1-cerebrum/4-frontal-lobe/` |
| 5 Parietal lobe | Reads all the input | 5a Thalamus: the input gate | P5.2, P5.5 | `1-cerebrum/5-parietal-lobe/` |
| 6 Temporal lobe | Turns words into meaning | 6a Amygdala: what matters most | P6.2, P6.8 | `1-cerebrum/6-temporal-lobe/` |
| 7 Occipital lobe | Sees images and patterns | none | P7.1, P7.2 | `1-cerebrum/7-occipital-lobe/` |
| 8 Hypothalamus | Keeps the set points | 8a Insula: effort and mode | P8.3, P8.4, P8.8 | `8-hypothalamus/` |
| 9 Hippocampus | Remembers and files | 9a Sleep replay; 9b Pruning review | P9.2, P9.3, P9.10, P9.11 | `9-hippocampus/` |

## How a challenge flows through the brain

The same path as a question (P1.5), then a night of learning.

| Step | Brain part | What it does |
| --- | --- | --- |
| Safety gate on the draw and the card | 3a Reticular formation | Stops an unsafe challenge before it is solved |
| Card, key, "done means", facts | 5 Parietal lobe, 6 Temporal lobe | Reads everything and makes sure it is understood |
| Top lessons | 6a Amygdala, 9 Hippocampus | Brings forward the lessons that matter most |
| Helper plan and size | 8a Insula | Sets the effort budget before the work |
| Options, model, answer | 4 Frontal lobe with the field runtimes | Decides; the small brains do the field work |
| Prediction, release checks, grade | 2 Cerebellum | Compares the result with the goal |
| Gap between prediction and grade | 3b Midbrain dopamine centre | The learning signal |
| A low score starts the review | 3c Locus coeruleus | The alarm: stop and look again |
| Case file, review, lessons | 9 Hippocampus, 9a Sleep replay | Remembers the whole case and learns from it |
| Script fix, experiment, growth | 2 Cerebellum, 4a Prefrontal cortex | Corrects the system itself; keeps only what wins |

## Which part owns each script

All scripts sit in the cerebellum folder, because the cerebellum runs learned movements without thinking about them (the three MLI scripts sit with their runtime, and one frozen script with the Notion backup). Each one works for one brain part.

| Script | Owner | Job for that part |
| --- | --- | --- |
| `brain_check.py` | 2 Cerebellum | Compares the system with the brain concept |
| `build_pages.py` | 1b Corpus callosum | Carries records from the files to the readable pages |
| `case_file.py` | 9a Sleep replay | Keeps each test and challenge, and starts its review |
| `check_atlas.py` | 2 Cerebellum | Compares every change with the rules |
| `checkup.py` | 3 Brain stem | Measures the vital signs once a month |
| `experiment.py` | 2 Cerebellum | Tries a change, compares, keeps what wins |
| `facts.py` | 5 Parietal lobe | Checks that what was read from the world is still true |
| `growth.py` | 4a Prefrontal cortex | Shows where to grow next, so growth is planned |
| `helper_plan.py` | 8a Insula | Holds the effort budget of a run |
| `import_notion_tables.py` | 9 Hippocampus | Old memory: it copied the Notion tables once, and is frozen now |
| `live_settings.py` | 8 Hypothalamus | One live value for each set point |
| `load_map.py` | 5a Thalamus | Lets in only the files a job needs |
| `mli_frame.py` | 2 Cerebellum | Stops an answer that does not meet its goal |
| `mli_numbers.py` | 2 Cerebellum | Compares each figure with the model |
| `mli_pick.py` | 4b Basal ganglia | Releases one challenge out of all possible ones |
| `notion_map.py` | 7 Occipital lobe | Draws the whole brain as a picture in Notion |
| `run_sheet.py` | 4a Prefrontal cortex | Keeps a run on its goal until every step is done |
| `shared_rules.py` | 1b Corpus callosum | Keeps shared rules the same in every small brain |
| `subfield_watch.py` | 7 Occipital lobe | Sees patterns in the questions: a new sub-field |
| `text_filter.py` | 3a Reticular formation | Stays awake for dangerous text before it is saved |
| `top_lessons.py` | 6a Amygdala | Tags the lessons that matter most for the task |
| `truth.py` | 3b Midbrain dopamine centre | Measures what really got better or worse |

## What guards each concept point

The guard is a function in `check_atlas.py` or `brain_check.py` that runs on every change.

| Point | Name | Guards | What it stops |
| --- | --- | --- | --- |
| 1 | Brains within a brain | `structure`, `parts` | A runtime without its parts, or a system without its Conductor |
| 2 | Nine brain parts, everywhere | `structure`, `parts`, `places` | A missing part or sub-part, another job for a part, a file outside the brain |
| 3 | Fields of study | `subfield_rule`, `fields` | A sub-field outside its main field, a main field without a runtime |
| 4 | Kernels underneath | `concept` | A kernel that is gone from the brain stem |
| 5 | Safety first | `flow`, `lighter_brain`, `settings_guard` | Safety that is not first and last, or that leaves the always-read parts |
| 6 | GitHub is the master | `improve_safely`, `places` | Saved outside text that gives orders; files outside the brain |
| 7 | Kurt decides and is told | `lost_rules`, `settings_guard`, `concept_lock` | A rule removed, a pass mark lowered or the concept changed without his label |
| 8 | It grows by itself, inside these lines | `growth_engine`, `lessons_for_expansion`, `concept_lock` | Growth without its rules; lessons that are lost |
| 9 | Nothing is deleted | `lost_rules`, `improve_safely` | A rule line or a case file that disappears |
| 10 | Plain words for Kurt | `structure` | A runtime without its English name or without INSTALL & ACTIVATE last |
| 11 | Doctoral depth in every field of study | `filing_gate`, `fields` | A runtime without doctoral depth, a field without a runtime |
| 12 | Top-notch sources | `fields`, `improve_safely` | A runtime that names no sources, a fact past its check date |
| 13 | Born from the system's own work or Kurt's uploads | `subfield_rule`, `filing_gate`, `compatible_by_build` | A new brain that is not in brain shape, or not under its field |

What a script cannot prove: that a part does its job well in a real answer. The fixed test set, the challenges and Kurt's verdicts show that.
