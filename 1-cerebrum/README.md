# 1 Cerebrum (thinking)

**Brain:** it does conscious thought and holds the lobes. **Runtime:** it hosts and coordinates the other runtimes.

## Inside the cerebrum

| Folder | Brain part | What it holds |
| --- | --- | --- |
| [conductor/](conductor/) | 1a Cerebral cortex | START HERE: the Conductor's nine parts (load in order), the [recall files](conductor/recall/) with rules for special jobs (opened only when the load map says so), plus the library map, command list, concept lock (CONCEPT.md), the [brain architecture](conductor/BRAIN-ARCHITECTURE.md), Master Index, Recipe Index, Discovery Summary and access instructions |
| [runtimes/](runtimes/) | 1a Cerebral cortex | The <!-- fact:runtimes -->16<!-- /fact --> small brains: [field/](runtimes/field/) (<!-- fact:main -->11<!-- /fact --> main fields, ISCED 00 to 10, with their <!-- fact:sub -->4<!-- /fact --> sub-field runtimes inside, for example Dr. Meridian and Dr. Nexus under [asklepion/subfields/](runtimes/field/asklepion/subfields/)), [system/](runtimes/system/) (ATLAS MLI). Rules shared by many runtimes: [SHARED-RULES.md](runtimes/SHARED-RULES.md) |
| (inside the Conductor) | 1b Corpus callosum | Hand-offs, the shared workspace and the wiring map (Conductor P1.6, P1.6A, P1.12) |
| [4-frontal-lobe/](4-frontal-lobe/) | 4 Frontal lobe | Decision: how runtimes are picked and how changes are approved |
| [5-parietal-lobe/](5-parietal-lobe/) | 5 Parietal lobe | Sensation: the inbox for new runtimes, the load map, facts with an end date |
| [6-temporal-lobe/](6-temporal-lobe/) | 6 Temporal lobe | Hearing: understanding checks and the dictionary |
| [7-occipital-lobe/](7-occipital-lobe/) | 7 Occipital lobe | Vision: images and patterns |

Each runtime folder has a `README.md` (its card) and nine part files, `part-1-cerebrum.txt` to `part-9-hippocampus.txt`. Full list: [runtimes table](../9-hippocampus/runtimes-table.md).
