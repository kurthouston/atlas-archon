# ATLAS ARCHON

One big brain (the Conductor) holding small brains (the runtimes). For each question it picks the right runtimes and tools, keeps safety first, and learns from every answer.

## How to use it

- **Ask:** in a chat with Claude, say *"Atlas Archon, [your question]"*.
- **Add a new runtime:** open **Issues → New issue → New runtime** and paste it. Claude files it in nine parts and asks for your yes.
- **Change a rule or runtime:** Claude drafts it as a pull request; nothing changes until you say yes. See [How changes work](HOW-CHANGES-WORK.md).

## Status

- [Health](HEALTH.md): green or red for every part
- Conductor 4.1 · 13 runtimes · 2 kernels · 171 tools · 15 recipes
- Self-learning: see [AUTONOMY.md](AUTONOMY.md) (shadow mode for 10 challenges, then automatic)
- Challenges: [ATLAS MLI](1-cerebrum/runtimes/system/mli/README.md). Say *"MLI run now"* for one, or *"MLI schedule daily 8pm"* to schedule them. Only results and lessons are kept: [results](9-hippocampus/mli/results.md)
- [What's new](WHATS-NEW.md)

## The nine brain parts

| Part | What it does | What lives here |
| --- | --- | --- |
| [1 Cerebrum](1-cerebrum/) | Thinks and hosts the runtimes | The Conductor (START HERE) and the 13 runtimes |
| [2 Cerebellum](2-cerebellum/) | Checks the result and corrects | Quality gate, Brain Standard, tests, routing log summary |
| [3 Brain stem](3-brain-stem/) | Always-on safety | The two kernels |
| [4 Frontal lobe](4-frontal-lobe/) | Decides which runtimes to use | How picking works |
| [5 Parietal lobe](5-parietal-lobe/) | Reads all the input | The inbox for new runtimes |
| [6 Temporal lobe](6-temporal-lobe/) | Checks it really understood | Understanding checks |
| [7 Occipital lobe](7-occipital-lobe/) | Reads images and patterns | Image rules |
| [8 Hypothalamus](8-hypothalamus/) | Keeps tone, length and effort in range | How to use, settings |
| [9 Hippocampus](9-hippocampus/) | Remembers and files | The tables, lessons and old versions |

## Help

- [Dictionary](DICTIONARY.md): the words used here, explained simply
- [How changes work](HOW-CHANGES-WORK.md)
- [Change history](CHANGELOG.md) (technical)

## For an AI reading this

1. Read the Conductor first: `1-cerebrum/conductor/part-1-cerebrum.txt` to `part-9-hippocampus.txt`, in order, as ONE runtime.
2. Pick runtimes with `1-cerebrum/conductor/master-index.md` and the runtime cards (`README.md` in each runtime folder).
3. Open a runtime's nine parts only when it is picked.
4. Bring forward only APPROVED lessons (`9-hippocampus/lessons.md`).
5. Log every enquiry as a GitHub Issue with the label `routing-log` (Conductor P9.3).
6. Never load anything in `9-hippocampus/archive/` or `9-hippocampus/notion-backup/`.
