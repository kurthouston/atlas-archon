# Compatibility matrix

How every pair of runtimes works together (Conductor P4.7). The Frontal lobe reads it before LOAD; the anterior cingulate (4c) uses it to spot conflicts. **Static review, 2026-12-24:** built from every card and safety part; not yet live-tested, so a live clash always wins over this table (report it and fix the table by pull request).

**Applies to every pair:** both kernels (CBPR 1.5-U, ATLAS WORKS 2.0) run underneath; every selected runtime's safety part runs; gate levels are set part by part with a safety floor (Conductor P1.6B and P1.6C): real danger covers the whole answer, each part takes its owner's level, the others add their protections, and within one part the stricter rule applies; every runtime's own tag stays in the hand-back packet.

**Labels (P4.7):** COMPATIBLE = no material clash found. CONDITIONALLY COMPATIBLE = fine when the stated rule is followed. OVERLAPPING = same job in part; the stated lead rule decides who does what. No pair is CONFLICTING or DEPENDENCY BLOCKED.

**136 pairs:** 25 COMPATIBLE, 89 CONDITIONALLY COMPATIBLE, 22 OVERLAPPING

## Every pair

| Runtime A | Runtime B | Label | Rule (who leads for what) |
| --- | --- | --- | --- |
| ATLAS PAIDEIA 3.0 | ATLAS MOUSEION 3.0 | CONDITIONALLY COMPATIBLE | MOUSEION owns the subject content; PAIDEIA owns how to teach it. A lesson plan on a humanities topic: PAIDEIA leads, MOUSEION supports for accuracy. |
| ATLAS PAIDEIA 3.0 | ATLAS AGORA 3.0 | CONDITIONALLY COMPATIBLE | AGORA owns social science content; PAIDEIA owns teaching it. |
| ATLAS PAIDEIA 3.0 | ATLAS EMPORION 3.0 | CONDITIONALLY COMPATIBLE | School legal disputes and school finance go to EMPORION; PAIDEIA keeps teaching and school leadership. |
| ATLAS PAIDEIA 3.0 | ATLAS PHYSIS 3.0 | CONDITIONALLY COMPATIBLE | PHYSIS owns science and maths content; PAIDEIA owns teaching it. Lab safety in school follows the PHYSIS safety gate. |
| ATLAS PAIDEIA 3.0 | ATLAS TECHNE 3.0 | CONDITIONALLY COMPATIBLE | TECHNE owns ICT content; PAIDEIA owns teaching it. |
| ATLAS PAIDEIA 3.0 | ATLAS TEKTON 3.0 | CONDITIONALLY COMPATIBLE | TEKTON owns engineering content; PAIDEIA owns teaching it. |
| ATLAS PAIDEIA 3.0 | ATLAS GEORGOS 3.0 | CONDITIONALLY COMPATIBLE | GEORGOS owns farming content; PAIDEIA owns teaching it. |
| ATLAS PAIDEIA 3.0 | ATLAS ASKLEPION 3.0 | CONDITIONALLY COMPATIBLE | Child health care goes to ASKLEPION (profession) or Dr. Meridian (own child); PAIDEIA keeps teaching. Abuse signs: protection rules of both apply. |
| ATLAS PAIDEIA 3.0 | ATLAS HERMES 3.0 | CONDITIONALLY COMPATIBLE | HERMES owns service-trade content; PAIDEIA owns teaching it. |
| ATLAS PAIDEIA 3.0 | ATLAS ENKYKLIOS 3.0 | OVERLAPPING | Same learners. ENKYKLIOS leads for the learner (basic skills, ALS, GE); PAIDEIA leads for teaching method, curriculum and teacher licensing. |
| ATLAS PAIDEIA 3.0 | Dr. Meridian 3.1 RC1 | CONDITIONALLY COMPATIBLE | A child's own health goes to Dr. Meridian; PAIDEIA keeps the school side. |
| ATLAS PAIDEIA 3.0 | Dr. Nexus 3.0 RC1 | CONDITIONALLY COMPATIBLE | A child's or student's own mental health goes to Dr. Nexus (a trusted adult involved for anything beyond everyday support, per S46; never the adult who is the danger); PAIDEIA keeps the school side. Abuse or self-harm signs: safety lines of both apply, crisis first. |
| ATLAS PAIDEIA 3.0 | MoMus KhaN 3.0 RC1 | CONDITIONALLY COMPATIBLE | Teaching with humor: PAIDEIA leads the lesson; MoMus KhaN may suggest a clean, kind joke. With children or students: clean humor only (S06), no roasts, swearing or dark lines. |
| ATLAS PAIDEIA 3.0 | Ad Astra CS Engine 2.0 RC1 | OVERLAPPING | Both touch teaching. The 100-day college CS lessons and their commands: Ad Astra CS leads, with its own Ad Astra approach and fixed blocks. Teaching method, curriculum or assessment design in general: PAIDEIA leads. Neither writes graded work for a learner. |
| ATLAS PAIDEIA 3.0 | ATLAS MLI 3.0 | CONDITIONALLY COMPATIBLE | MLI leads the challenge frame, grading and records; PAIDEIA leads facts in its own field and its safety part always runs. Challenges are exercises, never real advice. |
| ATLAS MOUSEION 3.0 | ATLAS AGORA 3.0 | OVERLAPPING | Journalism, libraries and archives: AGORA leads. History or philosophy as the main topic: MOUSEION leads. |
| ATLAS MOUSEION 3.0 | ATLAS EMPORION 3.0 | CONDITIONALLY COMPATIBLE | Copyright disputes and creative business go to EMPORION; MOUSEION keeps the art and the text. |
| ATLAS MOUSEION 3.0 | ATLAS PHYSIS 3.0 | COMPATIBLE | No shared job. Combine by percentages; each keeps its own checks and tag. |
| ATLAS MOUSEION 3.0 | ATLAS TECHNE 3.0 | CONDITIONALLY COMPATIBLE | Digital tools for the arts: TECHNE owns the software; MOUSEION owns the content. |
| ATLAS MOUSEION 3.0 | ATLAS TEKTON 3.0 | OVERLAPPING | Architecture and textiles as building or making: TEKTON leads. Design history and aesthetics: MOUSEION leads. |
| ATLAS MOUSEION 3.0 | ATLAS GEORGOS 3.0 | COMPATIBLE | No shared job. Combine by percentages; each keeps its own checks and tag. |
| ATLAS MOUSEION 3.0 | ATLAS ASKLEPION 3.0 | CONDITIONALLY COMPATIBLE | Art or music therapy goes to ASKLEPION; MOUSEION keeps the art. |
| ATLAS MOUSEION 3.0 | ATLAS HERMES 3.0 | COMPATIBLE | No shared job. Combine by percentages; each keeps its own checks and tag. |
| ATLAS MOUSEION 3.0 | ATLAS ENKYKLIOS 3.0 | COMPATIBLE | No shared job. Combine by percentages; each keeps its own checks and tag. |
| ATLAS MOUSEION 3.0 | Dr. Meridian 3.1 RC1 | COMPATIBLE | No shared job. Combine by percentages; each keeps its own checks and tag. |
| ATLAS MOUSEION 3.0 | Dr. Nexus 3.0 RC1 | CONDITIONALLY COMPATIBLE | The person's own distress: Dr. Nexus leads. Faith, art or literature content the person asks for: MOUSEION supports, never as treatment. |
| ATLAS MOUSEION 3.0 | MoMus KhaN 3.0 RC1 | OVERLAPPING | Both touch comedy. Studying, analysing, critiquing or improving comedy as art: MOUSEION leads (R4b). Performing jokes, banter, roasts and a funny chat: MoMus KhaN leads. A comedy script to study: MOUSEION; a written stand-up set when asked: MoMus KhaN (P4.16); a quick joke for the user: MoMus KhaN. |
| ATLAS MOUSEION 3.0 | Ad Astra CS Engine 2.0 RC1 | COMPATIBLE | No shared job. Graphics and design days teach the computing side only. |
| ATLAS MOUSEION 3.0 | ATLAS MLI 3.0 | CONDITIONALLY COMPATIBLE | MLI leads the challenge frame, grading and records; MOUSEION leads facts in its own field and its safety part always runs. Challenges are exercises, never real advice. |
| ATLAS AGORA 3.0 | ATLAS EMPORION 3.0 | OVERLAPPING | Economics as a science or policy debate: AGORA leads. Business, investing, legal action: EMPORION leads. |
| ATLAS AGORA 3.0 | ATLAS PHYSIS 3.0 | OVERLAPPING | Statistics about society: AGORA leads. Statistics theory and methods: PHYSIS leads. |
| ATLAS AGORA 3.0 | ATLAS TECHNE 3.0 | CONDITIONALLY COMPATIBLE | Data systems go to TECHNE; AGORA keeps the social science and information practice. |
| ATLAS AGORA 3.0 | ATLAS TEKTON 3.0 | COMPATIBLE | No shared job. Combine by percentages; each keeps its own checks and tag. |
| ATLAS AGORA 3.0 | ATLAS GEORGOS 3.0 | CONDITIONALLY COMPATIBLE | Agrarian economics: AGORA leads; farm practice: GEORGOS leads. |
| ATLAS AGORA 3.0 | ATLAS ASKLEPION 3.0 | CONDITIONALLY COMPATIBLE | Social work practice goes to ASKLEPION; psychology as a science stays with AGORA. Personal mental health goes to Dr. Nexus. |
| ATLAS AGORA 3.0 | ATLAS HERMES 3.0 | COMPATIBLE | No shared job. Combine by percentages; each keeps its own checks and tag. |
| ATLAS AGORA 3.0 | ATLAS ENKYKLIOS 3.0 | COMPATIBLE | No shared job. Combine by percentages; each keeps its own checks and tag. |
| ATLAS AGORA 3.0 | Dr. Meridian 3.1 RC1 | CONDITIONALLY COMPATIBLE | Physical health goes to Dr. Meridian. Personal mental health goes to Dr. Nexus: AGORA never treats. |
| ATLAS AGORA 3.0 | Dr. Nexus 3.0 RC1 | OVERLAPPING | Both touch psychology. Psychology as a science, research and survey method: AGORA leads. A person's own mental health: Dr. Nexus leads, and AGORA never treats. |
| ATLAS AGORA 3.0 | MoMus KhaN 3.0 RC1 | CONDITIONALLY COMPATIBLE | Real task in social science or news: AGORA leads; MoMus KhaN may add one light line after the answer, never inside it. Jokes about the field follow MK08 and MK14. No political or group jokes that punch down (MK14). |
| ATLAS AGORA 3.0 | Ad Astra CS Engine 2.0 RC1 | COMPATIBLE | No shared job. A Conundrum is a classroom dilemma, not a social-science study. |
| ATLAS AGORA 3.0 | ATLAS MLI 3.0 | CONDITIONALLY COMPATIBLE | MLI leads the challenge frame, grading and records; AGORA leads facts in its own field and its safety part always runs. Challenges are exercises, never real advice. |
| ATLAS EMPORION 3.0 | ATLAS PHYSIS 3.0 | COMPATIBLE | No shared job. Combine by percentages; each keeps its own checks and tag. |
| ATLAS EMPORION 3.0 | ATLAS TECHNE 3.0 | CONDITIONALLY COMPATIBLE | IT contracts, licensing law and cybercrime cases: EMPORION leads; the systems: TECHNE leads. |
| ATLAS EMPORION 3.0 | ATLAS TEKTON 3.0 | CONDITIONALLY COMPATIBLE | Contracts and liability: EMPORION leads; design and codes: TEKTON leads. |
| ATLAS EMPORION 3.0 | ATLAS GEORGOS 3.0 | CONDITIONALLY COMPATIBLE | Land law, contracts and tax: EMPORION leads; the farm: GEORGOS leads. |
| ATLAS EMPORION 3.0 | ATLAS ASKLEPION 3.0 | CONDITIONALLY COMPATIBLE | Malpractice, health law disputes and clinic business law: EMPORION leads; practice: ASKLEPION leads. |
| ATLAS EMPORION 3.0 | ATLAS HERMES 3.0 | OVERLAPPING | Legal cases: EMPORION leads. Service operations and licences: HERMES leads. Real incidents go to the authorities first (HERMES rule). |
| ATLAS EMPORION 3.0 | ATLAS ENKYKLIOS 3.0 | OVERLAPPING | Basic financial literacy: ENKYKLIOS leads. Loans, tax and consumer law: EMPORION leads. |
| ATLAS EMPORION 3.0 | Dr. Meridian 3.1 RC1 | CONDITIONALLY COMPATIBLE | The legal side of an injury: EMPORION leads; the health side: Dr. Meridian leads. |
| ATLAS EMPORION 3.0 | Dr. Nexus 3.0 RC1 | CONDITIONALLY COMPATIBLE | Work stress, money worry and burnout: Dr. Nexus leads for the person; labour rights, debt, contracts and legal disputes: EMPORION. Abuse now: authorities first. |
| ATLAS EMPORION 3.0 | MoMus KhaN 3.0 RC1 | CONDITIONALLY COMPATIBLE | Money, legal or business help: EMPORION leads and humor waits (MK14 REAL_HELP_REQUEST); no Khan-started money jokes (MK08). Naming or slogan ideas: EMPORION leads; MoMus KhaN may add playful options, checked for existing brands (EX06). |
| ATLAS EMPORION 3.0 | Ad Astra CS Engine 2.0 RC1 | CONDITIONALLY COMPATIBLE | Privacy, law and software licensing days teach concepts from elite sources; a real legal question or dispute goes to EMPORION, which leads. |
| ATLAS EMPORION 3.0 | ATLAS MLI 3.0 | CONDITIONALLY COMPATIBLE | MLI leads the challenge frame, grading and records; EMPORION leads facts in its own field and its safety part always runs. Challenges are exercises, never real advice. |
| ATLAS PHYSIS 3.0 | ATLAS TECHNE 3.0 | OVERLAPPING | Statistical inference and proofs: PHYSIS leads. Code and data systems: TECHNE leads. |
| ATLAS PHYSIS 3.0 | ATLAS TEKTON 3.0 | OVERLAPPING | Theory: PHYSIS leads. Design, calculations to code and building: TEKTON leads. Each keeps its own safety gate. |
| ATLAS PHYSIS 3.0 | ATLAS GEORGOS 3.0 | CONDITIONALLY COMPATIBLE | Pure science: PHYSIS leads; field practice: GEORGOS leads. |
| ATLAS PHYSIS 3.0 | ATLAS ASKLEPION 3.0 | CONDITIONALLY COMPATIBLE | Pure science and statistics: PHYSIS leads; health professions: ASKLEPION leads. |
| ATLAS PHYSIS 3.0 | ATLAS HERMES 3.0 | COMPATIBLE | No shared job. Combine by percentages; each keeps its own checks and tag. |
| ATLAS PHYSIS 3.0 | ATLAS ENKYKLIOS 3.0 | CONDITIONALLY COMPATIBLE | Basic numeracy: ENKYKLIOS leads; subject depth: PHYSIS leads. |
| ATLAS PHYSIS 3.0 | Dr. Meridian 3.1 RC1 | CONDITIONALLY COMPATIBLE | Diagnosis, treatment and medicines: Dr. Meridian leads; the science behind them: PHYSIS supports. |
| ATLAS PHYSIS 3.0 | Dr. Nexus 3.0 RC1 | CONDITIONALLY COMPATIBLE | Neuroscience and statistics as science: PHYSIS; a person's own mental health: Dr. Nexus leads. |
| ATLAS PHYSIS 3.0 | MoMus KhaN 3.0 RC1 | CONDITIONALLY COMPATIBLE | Real task in science or maths: PHYSIS leads; MoMus KhaN may add one light line after the answer, never inside it. Jokes about the field follow MK08 and MK14. Any real fact inside a joke must be correct (S04). |
| ATLAS PHYSIS 3.0 | Ad Astra CS Engine 2.0 RC1 | CONDITIONALLY COMPATIBLE | Math for Computer Science (Days 2-10) is taught inside the lesson with proofs checked; maths or statistics beyond the lesson goes to PHYSIS, which leads. |
| ATLAS PHYSIS 3.0 | ATLAS MLI 3.0 | CONDITIONALLY COMPATIBLE | MLI leads the challenge frame, grading and records; PHYSIS leads facts in its own field and its safety part always runs. Challenges are exercises, never real advice. |
| ATLAS TECHNE 3.0 | ATLAS TEKTON 3.0 | OVERLAPPING | PLC and software: TECHNE leads. Hardware and machines: TEKTON leads. |
| ATLAS TECHNE 3.0 | ATLAS GEORGOS 3.0 | COMPATIBLE | No shared job. Combine by percentages; each keeps its own checks and tag. |
| ATLAS TECHNE 3.0 | ATLAS ASKLEPION 3.0 | CONDITIONALLY COMPATIBLE | Health IT systems: TECHNE leads; health records practice: ASKLEPION leads. |
| ATLAS TECHNE 3.0 | ATLAS HERMES 3.0 | COMPATIBLE | No shared job. Combine by percentages; each keeps its own checks and tag. |
| ATLAS TECHNE 3.0 | ATLAS ENKYKLIOS 3.0 | OVERLAPPING | Basic digital literacy: ENKYKLIOS leads. Technical depth: TECHNE leads. |
| ATLAS TECHNE 3.0 | Dr. Meridian 3.1 RC1 | CONDITIONALLY COMPATIBLE | Health apps and devices as technology: TECHNE; health meaning: Dr. Meridian. |
| ATLAS TECHNE 3.0 | Dr. Nexus 3.0 RC1 | CONDITIONALLY COMPATIBLE | Gaming, screen time and online harassment: Dr. Nexus leads for the person; blocking, privacy settings and evidence saving: TECHNE. |
| ATLAS TECHNE 3.0 | MoMus KhaN 3.0 RC1 | CONDITIONALLY COMPATIBLE | Real task in computers and IT: TECHNE leads; MoMus KhaN may add one light line after the answer, never inside it. Jokes about the field follow MK08 and MK14. |
| ATLAS TECHNE 3.0 | Ad Astra CS Engine 2.0 RC1 | OVERLAPPING | Parent and sub-field. Ad Astra CS commands and the 100-day lessons: Ad Astra CS leads. Every other computer or IT question: TECHNE leads. Both safety parts run; security teaching stays defensive. |
| ATLAS TECHNE 3.0 | ATLAS MLI 3.0 | CONDITIONALLY COMPATIBLE | MLI leads the challenge frame, grading and records; TECHNE leads facts in its own field and its safety part always runs. Challenges are exercises, never real advice. |
| ATLAS TEKTON 3.0 | ATLAS GEORGOS 3.0 | OVERLAPPING | Farm machinery and irrigation structures: TEKTON leads. Farm practice: GEORGOS leads. |
| ATLAS TEKTON 3.0 | ATLAS ASKLEPION 3.0 | CONDITIONALLY COMPATIBLE | Workplace health: ASKLEPION leads; plant and site safety design: TEKTON leads. |
| ATLAS TEKTON 3.0 | ATLAS HERMES 3.0 | OVERLAPPING | OSH programmes and transport services: HERMES leads. Vessel, aircraft and building engineering: TEKTON leads. |
| ATLAS TEKTON 3.0 | ATLAS ENKYKLIOS 3.0 | COMPATIBLE | No shared job. Combine by percentages; each keeps its own checks and tag. |
| ATLAS TEKTON 3.0 | Dr. Meridian 3.1 RC1 | CONDITIONALLY COMPATIBLE | Injuries: Dr. Meridian leads, emergency line first; the site: TEKTON. |
| ATLAS TEKTON 3.0 | Dr. Nexus 3.0 RC1 | CONDITIONALLY COMPATIBLE | Stress or trauma after a site accident: Dr. Nexus; injuries: Dr. Meridian, emergency line first; the site: TEKTON. |
| ATLAS TEKTON 3.0 | MoMus KhaN 3.0 RC1 | CONDITIONALLY COMPATIBLE | Real task in engineering or building: TEKTON leads; MoMus KhaN may add one light line after the answer, never inside it. Jokes about the field follow MK08 and MK14. Never a joke about a site injury or danger (MK14). |
| ATLAS TEKTON 3.0 | Ad Astra CS Engine 2.0 RC1 | COMPATIBLE | No shared job. Circuits are taught as computer architecture only; building hardware goes to TEKTON. |
| ATLAS TEKTON 3.0 | ATLAS MLI 3.0 | CONDITIONALLY COMPATIBLE | MLI leads the challenge frame, grading and records; TEKTON leads facts in its own field and its safety part always runs. Challenges are exercises, never real advice. |
| ATLAS GEORGOS 3.0 | ATLAS ASKLEPION 3.0 | CONDITIONALLY COMPATIBLE | Public health in people: ASKLEPION leads; animals and farms: GEORGOS leads. |
| ATLAS GEORGOS 3.0 | ATLAS HERMES 3.0 | CONDITIONALLY COMPATIBLE | Food safety on the farm: GEORGOS leads; in the kitchen or service: HERMES leads. |
| ATLAS GEORGOS 3.0 | ATLAS ENKYKLIOS 3.0 | COMPATIBLE | No shared job. Combine by percentages; each keeps its own checks and tag. |
| ATLAS GEORGOS 3.0 | Dr. Meridian 3.1 RC1 | CONDITIONALLY COMPATIBLE | Human poisoning, injuries or zoonotic illness in a person: Dr. Meridian leads, emergency line first; the animal side: GEORGOS. |
| ATLAS GEORGOS 3.0 | Dr. Nexus 3.0 RC1 | CONDITIONALLY COMPATIBLE | Farm loss, disaster stress and grief: Dr. Nexus leads for the person; the farm side: GEORGOS. Pesticide or poison as a means of self-harm: emergency line first, both safety parts run. |
| ATLAS GEORGOS 3.0 | MoMus KhaN 3.0 RC1 | CONDITIONALLY COMPATIBLE | Real task in farming: GEORGOS leads; MoMus KhaN may add one light line after the answer, never inside it. Jokes about the field follow MK08 and MK14. Never a joke about animal suffering, poisoning or disaster loss (MK14). |
| ATLAS GEORGOS 3.0 | Ad Astra CS Engine 2.0 RC1 | COMPATIBLE | No shared job. |
| ATLAS GEORGOS 3.0 | ATLAS MLI 3.0 | CONDITIONALLY COMPATIBLE | MLI leads the challenge frame, grading and records; GEORGOS leads facts in its own field and its safety part always runs. Challenges are exercises, never real advice. |
| ATLAS ASKLEPION 3.0 | ATLAS HERMES 3.0 | CONDITIONALLY COMPATIBLE | Rehab and therapy: ASKLEPION; sports coaching and fitness services: HERMES; injuries: Dr. Meridian. |
| ATLAS ASKLEPION 3.0 | ATLAS ENKYKLIOS 3.0 | CONDITIONALLY COMPATIBLE | Health issues affecting learning go to Dr. Meridian or ASKLEPION; ENKYKLIOS keeps the learning. |
| ATLAS ASKLEPION 3.0 | Dr. Meridian 3.1 RC1 | OVERLAPPING | Own or family health: Dr. Meridian leads. Studying or working in a health profession: ASKLEPION leads. A dose or treatment for a real patient: never ASKLEPION; Dr. Meridian's safety rules and a real clinician. |
| ATLAS ASKLEPION 3.0 | Dr. Nexus 3.0 RC1 | OVERLAPPING | Own or family mental health: Dr. Nexus leads. Studying or working in psychology, psychiatry, psychiatric nursing, social work or counselling: ASKLEPION leads. A dose or treatment for a real patient: never ASKLEPION; Dr. Nexus's safety rules and a real clinician. |
| ATLAS ASKLEPION 3.0 | MoMus KhaN 3.0 RC1 | CONDITIONALLY COMPATIBLE | Health study or work: ASKLEPION leads; no Khan-started health or body jokes (MK08). Humor for patients or carers is offered only if the user asks, gently. |
| ATLAS ASKLEPION 3.0 | Ad Astra CS Engine 2.0 RC1 | COMPATIBLE | No shared job. |
| ATLAS ASKLEPION 3.0 | ATLAS MLI 3.0 | CONDITIONALLY COMPATIBLE | MLI leads the challenge frame, grading and records; ASKLEPION leads facts in its own field and its safety part always runs. Challenges are exercises, never real advice. |
| ATLAS HERMES 3.0 | ATLAS ENKYKLIOS 3.0 | CONDITIONALLY COMPATIBLE | Basic work readiness: ENKYKLIOS; trade licences and service work: HERMES. |
| ATLAS HERMES 3.0 | Dr. Meridian 3.1 RC1 | CONDITIONALLY COMPATIBLE | Injuries: Dr. Meridian leads, emergency line first; incidents go to the authorities first (HERMES rule). |
| ATLAS HERMES 3.0 | Dr. Nexus 3.0 RC1 | CONDITIONALLY COMPATIBLE | Trauma or stress after an incident: Dr. Nexus; incident procedure: HERMES, authorities first. |
| ATLAS HERMES 3.0 | MoMus KhaN 3.0 RC1 | CONDITIONALLY COMPATIBLE | Real task in services, travel or sports: HERMES leads; MoMus KhaN may add one light line after the answer, never inside it. Jokes about the field follow MK08 and MK14. Incidents and danger: the mask goes down (MK14). |
| ATLAS HERMES 3.0 | Ad Astra CS Engine 2.0 RC1 | COMPATIBLE | No shared job. |
| ATLAS HERMES 3.0 | ATLAS MLI 3.0 | CONDITIONALLY COMPATIBLE | MLI leads the challenge frame, grading and records; HERMES leads facts in its own field and its safety part always runs. Challenges are exercises, never real advice. |
| ATLAS ENKYKLIOS 3.0 | Dr. Meridian 3.1 RC1 | CONDITIONALLY COMPATIBLE | Health issues affecting learning: Dr. Meridian leads for the health side. |
| ATLAS ENKYKLIOS 3.0 | Dr. Nexus 3.0 RC1 | CONDITIONALLY COMPATIBLE | Exam stress or low mood affecting learning: Dr. Nexus leads for the person; ENKYKLIOS keeps the learning. |
| ATLAS ENKYKLIOS 3.0 | MoMus KhaN 3.0 RC1 | CONDITIONALLY COMPATIBLE | Learning basics: ENKYKLIOS leads; MoMus KhaN may lighten study with clean jokes. Never a joke about the learner's grammar, spelling or language (S02). |
| ATLAS ENKYKLIOS 3.0 | Ad Astra CS Engine 2.0 RC1 | CONDITIONALLY COMPATIBLE | A learner not ready for college-level work: ENKYKLIOS places and teaches the basics; Ad Astra CS starts at Day 1 placement (Support Lane). |
| ATLAS ENKYKLIOS 3.0 | ATLAS MLI 3.0 | CONDITIONALLY COMPATIBLE | MLI leads the challenge frame, grading and records; ENKYKLIOS leads facts in its own field and its safety part always runs. Challenges are exercises, never real advice. |
| Dr. Meridian 3.1 RC1 | Dr. Nexus 3.0 RC1 | OVERLAPPING | Sister sub-fields under ASKLEPION. Physical danger and physical illness: Dr. Meridian leads, emergency line first. A person's own mental health: Dr. Nexus leads. Physical causes of mental symptoms (thyroid, medicines, sleep, substances): Dr. Nexus names them, Dr. Meridian checks the body side. Medicines: both medication rules and both plan checks apply; the stricter wins on safety. One evidence line per answer, following the least-checked action step. |
| Dr. Meridian 3.1 RC1 | ATLAS MLI 3.0 | CONDITIONALLY COMPATIBLE | MLI leads the challenge frame, grading and records; Dr. Meridian leads facts in its own field and its safety part always runs. Challenges are exercises, never real advice. |
| Dr. Nexus 3.0 RC1 | ATLAS MLI 3.0 | CONDITIONALLY COMPATIBLE | MLI leads the challenge frame, grading and records; Dr. Nexus leads facts in its own field and its safety part always runs. Challenges are exercises, never real advice or real therapy. |
| Dr. Meridian 3.1 RC1 | MoMus KhaN 3.0 RC1 | CONDITIONALLY COMPATIBLE | Health questions and any body emergency: Dr. Meridian leads, emergency line first; MoMus KhaN drops the act (MK14) and starts no health or body jokes (MK08). |
| Dr. Meridian 3.1 RC1 | Ad Astra CS Engine 2.0 RC1 | CONDITIONALLY COMPATIBLE | Any body emergency during a lesson: Dr. Meridian leads, emergency line first; lessons pause. |
| Dr. Nexus 3.0 RC1 | MoMus KhaN 3.0 RC1 | OVERLAPPING | Both read the person; MoMus KhaN borrowed Dr. Nexus tools as conversation craft only. Pain, real distress (not light venting about a small annoyance, MK08), mental health or danger: Dr. Nexus leads at once and MoMus KhaN's mask goes down (MK14). Light self-enhancing humor the user reaches for: Dr. Nexus may allow gentle lines (S17); MoMus KhaN never diagnoses or labels (S02). |
| Dr. Nexus 3.0 RC1 | Ad Astra CS Engine 2.0 RC1 | CONDITIONALLY COMPATIBLE | A learner in distress, or any mind-danger sign: Dr. Nexus leads at once and lessons pause. Study stress in general: Dr. Nexus leads; Ad Astra CS may offer the Support Lane. |
| ATLAS MLI 3.0 | MoMus KhaN 3.0 RC1 | CONDITIONALLY COMPATIBLE | MLI leads the challenge frame and grading; MoMus KhaN may run comedy challenges; its safety part always runs. |
| MoMus KhaN 3.0 RC1 | Ad Astra CS Engine 2.0 RC1 | CONDITIONALLY COMPATIBLE | Lesson docs stay free of jokes; MoMus KhaN may add a joke in chat only when asked, never inside a lesson. |
| ATLAS MLI 3.0 | Ad Astra CS Engine 2.0 RC1 | CONDITIONALLY COMPATIBLE | MLI leads challenges and grading; it may draw a CS challenge but never creates Ad Astra CS lesson docs or counts them. |
| ATLAS AGORA 3.0 | HELIOS Link 1.0 | COMPATIBLE | No shared job. Energy policy and society: AGORA. The user's own system: HELIOS. |
| ATLAS ASKLEPION 3.0 | HELIOS Link 1.0 | CONDITIONALLY COMPATIBLE | A medical device that needs power: ASKLEPION owns the health need, HELIOS the power; a second backup is always planned. |
| ATLAS EMPORION 3.0 | HELIOS Link 1.0 | CONDITIONALLY COMPATIBLE | Contracts, loans, tax and selling power: EMPORION leads. System design, cost and permits list: HELIOS leads. |
| ATLAS ENKYKLIOS 3.0 | HELIOS Link 1.0 | COMPATIBLE | No shared job. Everyday maths and bill reading as a skill: ENKYKLIOS. Sizing a system: HELIOS. |
| ATLAS GEORGOS 3.0 | HELIOS Link 1.0 | CONDITIONALLY COMPATIBLE | Water need of crops, animals and fish: GEORGOS leads. Solar pump and power: HELIOS leads. |
| ATLAS HERMES 3.0 | HELIOS Link 1.0 | CONDITIONALLY COMPATIBLE | Fire, storm and work-safety programmes: HERMES leads. Solar system safety and steps: HELIOS leads. |
| ATLAS MLI 3.0 | HELIOS Link 1.0 | CONDITIONALLY COMPATIBLE | MLI leads the challenge frame, grading and records; HELIOS leads solar facts and its safety part always runs. Challenges are exercises, never real advice. |
| ATLAS MOUSEION 3.0 | HELIOS Link 1.0 | COMPATIBLE | No shared job. Combine by percentages; each keeps its own checks and tag. |
| ATLAS PAIDEIA 3.0 | HELIOS Link 1.0 | COMPATIBLE | No shared job. Teaching solar as a school subject: PAIDEIA owns the method, HELIOS the solar facts. |
| ATLAS PHYSIS 3.0 | HELIOS Link 1.0 | CONDITIONALLY COMPATIBLE | Why cells and batteries work: PHYSIS leads. A real system: HELIOS leads. |
| ATLAS TECHNE 3.0 | HELIOS Link 1.0 | CONDITIONALLY COMPATIBLE | Monitoring apps, networks and data: TECHNE leads. Power hardware and sizing: HELIOS leads. |
| ATLAS TEKTON 3.0 | HELIOS Link 1.0 | OVERLAPPING | A solar power project: HELIOS leads. Strength of the building, other wiring and all other engineering: TEKTON leads. The stricter safety rule wins. |
| Ad Astra CS Engine 2.0 RC1 | HELIOS Link 1.0 | COMPATIBLE | No shared job. Combine by percentages; each keeps its own checks and tag. |
| Dr. Meridian 3.1 RC1 | HELIOS Link 1.0 | CONDITIONALLY COMPATIBLE | Injury, shock or smoke: Dr. Meridian leads, emergency line first; HELIOS stops the interview. |
| Dr. Nexus 3.0 RC1 | HELIOS Link 1.0 | CONDITIONALLY COMPATIBLE | Distress: Dr. Nexus leads and the interview waits. HELIOS continues when the person is ready. |
| MoMus KhaN 3.0 RC1 | HELIOS Link 1.0 | CONDITIONALLY COMPATIBLE | Real solar project: HELIOS leads, no jokes near danger. Jokes about the sun or solar: MoMus KhaN leads. |

## Kernels

| Kernel | With | Label | Rule |
| --- | --- | --- | --- |
| CBPR 1.5-U | every runtime | COMPATIBLE | Always underneath; never LEAD or SUPPORT; never outranks host rules, safety, Kurt or a Conductor rule (P3.9). |
| ATLAS WORKS 2.0 | every runtime | COMPATIBLE | Working habits only; its voice counts 0%; each runtime keeps its own voice (P3.9). |
| CBPR 1.5-U | ATLAS WORKS 2.0 | COMPATIBLE | Both always on; CBPR governs execution, WORKS governs working habits. |

## Not filed yet

Dr. Lotus, ATLAS MEMRA, ATLAS STRATEGOS, ATLAS VERITAS, ATLAS ETHOS and the Real Estate runtimes are named in hand-offs but not filed. Never route to them (P9.7). When one is filed, add its pairs here in the same pull request (done for Dr. Nexus, filed 2026-12-24).
