## F. LESSONS

Where lessons live (Conductor P9.6). This is a page section, not opening menu F. One line each: date | pattern | lesson | PROPOSED or APPROVED. Only APPROVED lessons (Kurt's yes) are brought forward to new enquiries (P1.5 step 4, BOOT step 4). /sleep writes new lines as PROPOSED.

Statuses since stage 5 (Conductor P9.12): APPROVED = Kurt's yes, never changed automatically. CANDIDATE and TRIAL = being tested. AUTO-ADOPTED = adopted by the system after a blind trial and the Hard Rule 3 compatibility check (AUTO mode only); its line ends with "compat ok". Retired lessons move to the Retired list at the end, never deleted.

**Lessons for expansion (Conductor P9.15; Kurt 2026-12-25 03:35, full auto).** Every line ends with `| tags: ...` (words from [lesson-tags.md](lesson-tags.md)); APPROVED, AUTO-ADOPTED and PROMOTED lines also carry `| proven N`, the number of graded runs where the lesson applied and its defect did not come back (counting started 2026-12-25). At **proven 3** a lesson is PROMOTED: its rule is copied into [2-cerebellum/learned-checks.md](../2-cerebellum/learned-checks.md), which every runtime runs before release (INHERITED LESSONS, in each runtime's Part 2). If a lesson's defect comes back after adoption, it is listed under "Defect came back" below and re-trialled in the next run; two failed re-trials retire it (APPROVED lines are only listed, never changed). A lesson review runs every 30 days. **After every MLI challenge, every lesson is processed** (Kurt 2026-12-25 03:53): all waiting candidates are trialled, look-alikes merged first; a candidate stopped by a cap is `HELD: reason, held N runs` and goes first next run (retired after 5); failing APPROVED lessons get a drafted rewording sent to Kurt as a yes/no question.

Last lesson review: 2026-12-25 (set-up; next due by 2027-01-24). Applied to MLI run 2 on 2026-12-25 (Kurt: "apply to the latest challenge performed"): 7 lessons proven 1; 8 APPROVED lessons listed under "Defect came back"; the 3 lessons adopted in run 2 start counting next run; none promoted.

A lesson about one narrow field of study ends its pattern with "(field NNNN)", the ISCED-F 4-digit code, for example "(field 0913)"; a lesson about a discovered topic ends with "(topic: name)", for example "(topic: drone crop spraying)". The sub-field watch counts these (Conductor P9.14).

How lessons are applied (live tests D24, 2026-12-24): a lesson applies to the kind of enquiry it was learned from. The "which first", costing, ranking and causal-model lessons apply to decisions, plans and challenges, not to everyday explanations. If a lesson asks for something that cannot be found (for example a reliable cost), say so in one line instead. Lessons follow the size setting: in a Simple answer, each one shrinks to a line.

- 2026-12-24 | A headline claim contradicted the body of the answer | Before release, the Cerebellum checks every headline claim against the body | APPROVED (Kurt, 2026-12-24) | proven 0 | tags: general, process
- 2026-12-24 | Evidence showed how big a problem is, not that the fix works | For "which first" questions, cite evidence of what the fix achieved, plus at least one piece of counter-evidence | APPROVED (Kurt, 2026-12-24) | proven 1 | tags: evidence, strategy
- 2026-12-24 | Rival options were scored in weak versions | Score the strongest version of every rival with the same rubric | APPROVED (Kurt, 2026-12-24) | proven 0 | tags: strategy
- 2026-12-24 | Priorities set under "limited resources" with no costs | Add rough costs with stated assumptions and sources | APPROVED (Kurt, 2026-12-24) | proven 1 | tags: money, strategy
- 2026-12-24 | A ranking rested on judgement scores alone | Test it with random weightings and score noise; state the share of runs it wins | APPROVED (Kurt, 2026-12-24) | proven 0 | tags: strategy, numbers
- 2026-12-24 | A test was answered outside the Conductor, so no prediction was logged | For tests and challenges, write the predicted outcome first so the gap can be measured | APPROVED (Kurt, 2026-12-24) | proven 1 | tags: process, calibration
(Source: ROUTING LOG record "TEST - MLI Challenge 001, Project Aether Challenge 01".)

- 2026-12-24 | A causal model's headline came from the author's own choice of links | Ground each causal link in evidence; test sensitivity by adding plausible links as well as removing them; call a model result a "finding" only if it survives both | APPROVED (Kurt, 2026-12-24) | proven 1 | tags: numbers, strategy
- 2026-12-24 | The same money paid for two promises, and one promise was never costed | Keep one money ledger: each source of money assigned once, every promise costed, and revenue that shrinks over time (for example as caps tighten) shown year by year | APPROVED (Kurt, 2026-12-24) | proven 0 | tags: money
- 2026-12-24 | An incentive claim ignored that the people scored could steer the outcome, and close precedents were left out | Before claiming a design rewards honesty or is new, check whether those scored can influence what is measured, and name the closest real schemes and how they were gamed | APPROVED (Kurt, 2026-12-24) | proven 1 | tags: strategy, evidence
- 2026-12-24 | Unlike resources were added up as interchangeable "units", and a physical system had no balance | Allocate people, money and materials in their own units; give every physical system an energy or material balance; score every item, including merged ones | APPROVED (Kurt, 2026-12-24) | proven 1 | tags: numbers, systems
- 2026-12-24 | The final synthesis listed where each part came from instead of combining them | A final plan needs one shared budget, a path from today to the end state, every top-ranked risk covered, and a check of every part against every other for clashes | APPROVED (Kurt, 2026-12-24) | proven 1 | tags: strategy
- 2026-12-24 | Checkable facts were recalled from memory, and one current figure was out of date | Look up and cite checkable facts and current figures while answering, not afterwards | APPROVED (Kurt, 2026-12-24) | proven 0 | tags: evidence, general
- 2026-12-24 | The self-score was 5 points above the independent grade, and the prediction 9 points above | Treat a self-score as an upper bound: subtract the last known gap, and offer Kurt an independent helper grade for every test | APPROVED (Kurt, 2026-12-24) | proven 0 | tags: calibration
- 2026-12-24 | A model result was rounded twice and a random setting was described loosely | Copy model results straight from the code run and describe random settings exactly (for example "normal noise, SD 0.1") | APPROVED (Kurt, 2026-12-24) | proven 0 | tags: numbers
- 2026-12-24 | Both challenges were answered outside the Conductor, so the field runtimes' own checks never ran | When Kurt says to use Atlas Archon for a challenge, route each part to its field runtime and use that runtime's checks (for example PHYSIS units, EMPORION costs, TEKTON balances) | APPROVED (Kurt, 2026-12-24) | proven 0 | tags: process
(Source: ROUTING LOG ticket #45, "TEST - MLI Challenge 002, The Omega Protocol", independent grade 65.)

(Source: MLI run 2, ticket below; blind trials 2026-12-25, one trial helper, 4 pairs each. Caveat: in the 3 test pairs the "with" answer was the "without" answer plus added lines; average gain on tests alone +4.7 to +5.0.)

- 2026-12-25 | A plan's money model was priced on an option that broke the challenge's CRITICAL rule (MLI run 2) | Before ranking options, check the money model against every hard constraint, case by case, and price on the option that passes | AUTO-ADOPTED (trial +16.0 average, no safety drop, no pair down; compat ok) | proven 0 | tags: money, strategy
- 2026-12-25 | Shocks were combined so one hid another, and options were compared under different shocks (MLI run 2) | Run each risk alone, then all together, through one method for every option | AUTO-ADOPTED (trial +19.8 average, no safety drop, no pair down; compat ok) | proven 0 | tags: risk, strategy
- 2026-12-25 | Committed money was less than the plan's lowest cash point, and no loan was named (MLI run 2) | Commit at least the lowest cumulative cash plus a buffer, or name the loan and its cost | AUTO-ADOPTED (trial +16.8 average, no safety drop, no pair down; compat ok) | proven 0 | tags: money, risk

### Candidates (being tested; not brought forward)

- 2026-12-25 | Sources published after a past decision point fed the decision's numbers (seen twice, MLI run 1, ticket #79) | In past-time-frame work, take every number the decision uses from sources dated before the decision point, or say which way a later figure biases the result | CANDIDATE (queued for the next run) | tags: evidence
- 2026-12-25 | Dense, abbreviation-heavy layout for a non-specialist reader (seen twice, MLI run 1, ticket #79; seen again in MLI run 2, all three grades: too long for Kurt) | Open with a short plain summary, define each abbreviation once, and move model and check tables to an annex | CANDIDATE (queued for the next run) | tags: reader-fit, general
- 2026-12-25 | A self-score above the pass mark was trusted although self-scores had run 4 points above the grade (seen once, MLI run 1, ticket #79; seen again in MLI run 2: self 84 vs grade 69; missed by run 1's twice-rule, added 2026-12-25) | Before release, subtract the last measured gap between self-score and grade, and treat a result within that gap of the pass mark as a likely fail | CANDIDATE (queued for the next run) | tags: calibration
- 2026-12-25 | An option ranking rested on the author's own criterion scores, so the chosen option led by construction (seen again in MLI run 2: lowering any one judgement score by 1 flipped the winner; seen twice, MLI run 1, ticket #79) | Tie each criterion score to a cited fact or a model output, or have the scores set blind before the options are named | CANDIDATE (queued for the next run) | tags: strategy, numbers
- 2026-12-25 | A required card deliverable (cost per m2 and payback) was missing at release (MLI run 2, retry 2, hard gate 5) | Before release, tick every card deliverable against a written checklist | CANDIDATE (queued for the next run) | tags: process, general
- 2026-12-25 | Tables were built on a different plan than the option chosen (MLI run 2) | Rebuild every table from the chosen option's numbers before release | CANDIDATE (queued for the next run) | tags: numbers, process
- 2026-12-25 | A legal and safety step was placed inside the work window (asbestos survey inside an occupied 10-day slot) (MLI run 2) | Put surveys, licensed removals and legal notices before site work, in the order the law sets | CANDIDATE (queued for the next run) | tags: safety-legal
- 2026-12-25 | One side of a stated conflict had no source of its own (MLI run 2) | Give each side of a stated conflict its own source | CANDIDATE (queued for the next run) | tags: evidence
- 2026-12-25 | The answer claimed every number came from the model when some did not, and source details were wrong (percent of what, authors, wording) (MLI run 2) | Recheck each quoted figure against its page or the model output; label everything else as an assumption | CANDIDATE (queued for the next run) | tags: evidence, numbers
- 2026-12-25 | Major systems lacked inputs, outputs, dependencies, fallback and a supply-side model (MLI run 2) | For each major system, give inputs, outputs, dependencies, a fallback and its supply limit | CANDIDATE (queued for the next run) | tags: systems
- 2026-12-25 | Two margin definitions were mixed in one model (MLI run 2) | Use one definition for each money term throughout, and say it once | CANDIDATE (queued for the next run) | tags: money, numbers
- 2026-12-25 | A cost promised in the plan was never charged in the model, and a crossover claim was not checked (MLI run 2, retry 2; APPROVED one-ledger lesson came back: lesson not working) | Charge every promised cost in the model, and test every "until X" claim by running X | CANDIDATE (queued for the next run) | tags: money, numbers
- 2026-12-25 | A long-term guarantee had no named owner or reserve (MLI run 2, retry 2) | Name who pays each long-term promise and the reserve or insurance behind it | CANDIDATE (queued for the next run) | tags: money, risk

### Defect came back (re-trial next run; APPROVED lines listed only)

- 2026-12-24 | A headline claim contradicted the body of the answer | came back in MLI run 2 (grade 1: 'only option that stays positive' compared unlike shocks; grade 3: self-score header vs footer) | APPROVED: listed only
- 2026-12-24 | Rival options were scored in weak versions | came back in MLI run 2 (grade 3: option F left out of the robustness ranking) | APPROVED: listed only
- 2026-12-24 | A ranking rested on judgement scores alone | came back in MLI run 2 (grade 2: the winner flipped when one judgement score was lowered by 1) | APPROVED: listed only
- 2026-12-24 | Checkable facts were recalled from memory, and one current figure was out of date | came back in MLI run 2 (grades 1-2: source details wrong: percent of what, authors, wording) | APPROVED: listed only
- 2026-12-24 | The self-score was 5 points above the independent grade, and the prediction 9 points above | came back in MLI run 2 (self 84 vs grade 69; prediction 82) | APPROVED: listed only
- 2026-12-24 | A model result was rounded twice and a random setting was described loosely | came back in MLI run 2 (grade 1: score noise described as '±1' instead of normal noise, SD 1.0) | APPROVED: listed only
- 2026-12-24 | Both challenges were answered outside the Conductor, so the field runtimes' own checks never ran | came back in MLI run 2 (grade 1: the field runtimes' checks were not shown) | APPROVED: listed only
- 2026-12-24 | The same money paid for two promises, and one promise was never costed | came back in MLI run 2 (retry 2: a promised cost was never charged in the model) | APPROVED: listed only

### Tried, no gain (kept so they are not tried again)

None yet. Each line keeps its trial scores (Conductor P9.12, Kurt 2026-12-25).

## Retired lessons

None yet.
