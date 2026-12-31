# 🧠 ATLAS ARCHON

One big brain (the Conductor) holding small brains (the runtimes). For each question it picks the right runtimes and tools, keeps safety first, and learns from every answer. Everything is arranged like a brain: each folder is a brain part, and each file lives in the part whose job it does.

## The brain

```
🧠 ATLAS ARCHON
│
├── 1 CEREBRUM ............ thinking · holds the lobes
│   ├── conductor/ .......... START HERE: the big brain's 9 parts   (1a cerebral cortex)
│   ├── runtimes/ ........... the small brains (runtimes)           (1a cerebral cortex)
│   │                         hand-offs and wiring between them     (1b corpus callosum)
│   ├── 4 FRONTAL LOBE ...... decision · how changes are approved   (4a 4b 4c)
│   ├── 5 PARIETAL LOBE ..... sensation · the inbox for new runtimes (5a thalamus)
│   ├── 6 TEMPORAL LOBE ..... hearing · the dictionary              (6a amygdala)
│   └── 7 OCCIPITAL LOBE .... vision · images and patterns
│
├── 8 HYPOTHALAMUS ........ internal balance · settings and set points (8a insula)
├── 9 HIPPOCAMPUS ......... memory · lessons, tools, recipes, history  (9a 9b)
├── 2 CEREBELLUM .......... balance · quality gate, tests, automatic checks
└── 3 BRAIN STEM .......... breathing · always-on safety, kernels, health (3a 3b 3c)
```

| Part | Open it | What it does | What lives here |
| --- | --- | --- | --- |
| 1 Cerebrum | [1-cerebrum/](1-cerebrum/) | Thinks; hosts the runtimes; holds the 4 lobes | [START HERE](1-cerebrum/conductor/), the [<!-- fact:runtimes -->16<!-- /fact --> runtimes](9-hippocampus/runtimes-table.md) |
| 4 Frontal lobe | [1-cerebrum/4-frontal-lobe/](1-cerebrum/4-frontal-lobe/) | Decides | [How changes work](1-cerebrum/4-frontal-lobe/HOW-CHANGES-WORK.md) |
| 5 Parietal lobe | [1-cerebrum/5-parietal-lobe/](1-cerebrum/5-parietal-lobe/) | Reads all the input | The inbox for new runtimes, the load map, facts with an end date |
| 6 Temporal lobe | [1-cerebrum/6-temporal-lobe/](1-cerebrum/6-temporal-lobe/) | Checks it really understood | [Dictionary](1-cerebrum/6-temporal-lobe/DICTIONARY.md) |
| 7 Occipital lobe | [1-cerebrum/7-occipital-lobe/](1-cerebrum/7-occipital-lobe/) | Reads images and patterns | Image rules |
| 8 Hypothalamus | [8-hypothalamus/](8-hypothalamus/) | Keeps tone, effort and settings in range | [Autonomy settings](8-hypothalamus/AUTONOMY.md), how to use, MLI commands |
| 9 Hippocampus | [9-hippocampus/](9-hippocampus/) | Remembers and files | Lessons, tools, recipes, MLI results, case files, [what's new](9-hippocampus/WHATS-NEW.md), old versions |
| 2 Cerebellum | [2-cerebellum/](2-cerebellum/) | Checks the result and corrects | Quality gate, tests, experiments, Brain Standard, automatic checks |
| 3 Brain stem | [3-brain-stem/](3-brain-stem/) | Always-on safety | Kernels, [health page](3-brain-stem/HEALTH.md) |

## How a question flows through the brain

Brain stem (danger scan) → Parietal (read the input) → Temporal (understand; Occipital for images) → Hippocampus (bring back lessons) → Hypothalamus (set the effort) → Frontal (pick the runtimes) → Cerebellum (predict) → small brains (do the work) → Cerebellum (check) → Hypothalamus (tone and length) → Cerebrum (one answer) → Brain stem (final safety net) → Hippocampus (log and learn). Full steps: Conductor P1.5.

## How to use it

- **Ask:** in a chat with Claude, say *"Atlas Archon, [your question]"*.
- **Challenges:** say *"MLI run now"* for one. Scheduled challenges run by themselves 3 times a month at 12:00 am Manila (10th, 20th and last day) ([schedule](9-hippocampus/mli/schedule.md)). Results, lessons and every challenge are kept ([results](9-hippocampus/mli/results.md), [case files](9-hippocampus/cases/README.md)).
- **Add a new runtime:** open **Issues → New issue → New runtime** and paste it. Claude files it in nine parts.
- **Change a rule or runtime:** Claude drafts it as a pull request. See [How changes work](1-cerebrum/4-frontal-lobe/HOW-CHANGES-WORK.md).

## Status

- [Health](3-brain-stem/HEALTH.md): green or red for every part
- Conductor 4.1 · <!-- fact:runtimes -->16<!-- /fact --> runtimes (<!-- fact:main -->11<!-- /fact --> main fields, <!-- fact:sub -->4<!-- /fact --> sub-fields, <!-- fact:system -->1<!-- /fact --> system) · <!-- fact:kernels -->2<!-- /fact --> kernels · <!-- fact:tools -->207<!-- /fact --> tools · <!-- fact:recipes -->15<!-- /fact --> recipes · <!-- fact:pairs -->120<!-- /fact --> runtime pairs checked (numbers filled in automatically)
- Self-learning: automatic (AUTO since 2026-12-24; [autonomy settings](8-hypothalamus/AUTONOMY.md)). Waiting for your yes: [waiting-for-kurt](9-hippocampus/waiting-for-kurt.md). Monthly check-up: [CHECKUP](3-brain-stem/CHECKUP.md)
- GitHub is the only home since 2026-12-24 13:31. Notion shows a read-only map of it (hierarchy trees), rebuilt on every change.

## For an AI reading this

1. Read the Conductor first: `1-cerebrum/conductor/part-1-cerebrum.txt` to `part-9-hippocampus.txt`, in order, as ONE runtime (Conductor P1.9). All safety rules and Hard Rules are in these nine parts.
1b. Read the [load map](1-cerebrum/5-parietal-lobe/LOAD-MAP.md) and open only the files it lists for this job (Conductor P1.13). In doubt, open the file. Never do a special job from the short line in a part.
2. Pick runtimes with `1-cerebrum/conductor/master-index.md` and the runtime cards (`README.md` in each runtime folder).
3. Open a runtime's nine parts only when it is picked.
4. Bring forward only APPROVED lessons (`9-hippocampus/lessons.md`).
5. Log every enquiry as a GitHub Issue with the label `routing-log` (Conductor P9.3).
6. Never load anything in `9-hippocampus/archive/` or `9-hippocampus/notion-backup/` to answer a question. Exception: `archive/records/` is opened while filing a runtime (Conductor P9.5).
7. Where each file lives: `1-cerebrum/conductor/library-map.md` (Conductor P1.8).
