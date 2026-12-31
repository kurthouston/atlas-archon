# Facts with an end date

The parietal lobe keeps the picture of the world up to date. A law can be replaced, a hotline can close. So every law and every emergency or crisis number in the rules has one row in [registry.csv](registry.csv): where it was last confirmed, on what day, and the day it must be looked at again.

| Kind | Looked at again after |
| --- | --- |
| hotline | 90 days |
| fee, exam | 180 days |
| law, statistic | 365 days |

| Status | Meaning |
| --- | --- |
| NOT CHECKED | It is in the rules but was never confirmed live since this list exists. Say so when it matters, and look it up |
| OK | Confirmed on the day shown, at the link shown |
| CHANGED | It is different now. The rule gets a new line with the right fact, through a pull request |
| GONE | Repealed or closed. The row stays, so nobody adds it back |

**Never write a date for a check that did not happen.** A row says OK only after a live look at a source, with its link. The checks refuse OK without a link and a day.

**How it stays fresh.** Every challenge run looks up the next six that are due (hotlines first, then the laws that most rules use), and the monthly check-up lists what is late. A new law or number in a rule must get its row in the same pull request, or the checks fail.

**It does not replace a live check.** The Current Law Check and the crisis-line rules (Conductor part 3) still decide what may be shown in an answer. Fees and statistics are added here when a rule states one.

Tool: `2-cerebellum/scripts/facts.py`. Idea from Agent Brain Hub (MIT), in our own words.
