# Tool families

How the 207 tools work together across runtimes (Conductor P4.6). Tools that do the same kind of job in different runtimes form one family. **In each answer, one tool per family leads**: the tool of the runtime that owns that part of the question (by the pair rules in the [compatibility matrix](compatibility-matrix.md)). The others add only their field-specific checks, so no job is done twice and formats never clash.

**Never merged:** safety gates and safety coaches. Every selected runtime's safety tools always run (Hard Rule 1); levels combine on the common gate scale (Conductor P1.6B).

**Static review, 2026-12-24.** A clash found live wins: report it and fix this page by pull request. Every new tool joins a family here in the same pull request that files it.

| Family | Job | Tools | Count |
| --- | --- | --- | --- |
| TF01 Concept explainers | Explain ideas and terms in a field. | AG-T01, EN-T01, HW-T01, IT-T01, NS-T01, SS-T01, SV-T01, BL-T01 | 8 |
| TF02 Careers, degrees and licences | Guide study paths, licences, board exams and work abroad. | AG-T12, AH-T01, BL-T12, EN-T12, HW-T12, IT-T12, NS-T12, SS-T12, SV-T12, EDU-T01, EDU-T02, GN-T06 | 12 |
| TF03 Exam and study coaches | Exam review, homework help and study methods. | HW-T02, NS-T11, SV-T02, GN-T05, GN-T07 | 5 |
| TF04 Always-on safety gates | Check every message for danger before any tool runs. | NS-T08, AH-T09, EDU-T09, BR-CORE 3.0, KR-CB-05, MK14 2.0 | 6 |
| TF05 Topic safety coaches | Teach safe practice in a topic (sites, food, medicines, chemicals, online, systems). | EN-T10, SV-T07, SV-T04, AG-T10, HW-T05, GN-T08, IT-T08 | 7 |
| TF06 Urgency, triage and hazard routing | Say how urgent something is and send real emergencies to the right people. | BR-DECIDE 3.0, AG-T06, NS-T10 | 3 |
| TF07 Evidence, sources and study appraisal | Find top sources, check claims and rate studies. | AH-T02, AH-T10, EDU-T05, NS-T06, NS-T07, HW-T10, SS-T06, SS-T09, GN-T10, FD-COMPARE 2.0, FD-GLOBAL 2.0, FD-LINEAGE 2.0, FD-LIVE 2.0, FD-SOURCE 2.0, FD-STUDY 2.0, KR-AW-03, NX-LEVEL 2.0, NX-SOURCE 2.0, NX-LINEAGE 2.0, NX-COMPARE 2.0, NX-LIVE 2.0, NX-GLOBAL 2.0, NX-STUDY 2.0, AC-T03 | 24 |
| TF08 Statistics, data and charts | Read data, run statistics and read charts. | NS-T05, NS-T09, SS-T03, SS-T04, SS-T05, IT-T06 | 6 |
| TF09 Calculators and problem solvers | Work out numbers step by step, with units. | NS-T02, NS-T03, NS-T04, EN-T02, EN-T09, BL-T05, AG-T09, GN-T04 | 8 |
| TF10 Law, permits and compliance | Explain laws, standards, permits and compliance. | BL-T04, BL-T06, BL-T10, BL-T11, EN-T03, EN-T11, HW-T08, AG-T11, EDU-T03 | 9 |
| TF11 Privacy and identity protection | Keep people from being identified and personal data safe. | FD-REID 2.0, IT-T09, NX-QUERYPRIV 2.0 | 3 |
| TF12 Documents, reading and writing | Read, outline and write documents and texts. | BL-T09, HW-T11, AH-T04, GN-T02, GN-T03, SS-T10, SS-T11 | 7 |
| TF13 Comparison and argument | Compare countries, traditions, theories or options fairly. | AH-T03, AH-T11, EDU-T10, SS-T02, IT-T11 | 5 |
| TF14 Case finders | Bring real, documented cases into the answer. | AH-T12, EDU-T11 | 2 |
| TF15 Teaching and learning design | Design lessons, assessments, support and placement. | EDU-T04, EDU-T06, EDU-T07, EDU-T08, GN-T01, GN-T12, AC-T04, AC-T05 | 8 |
| TF16 Brain-part tools (Dr. Meridian) | Dr. Meridian's own brain parts as tools, and the clinical plan and provenance tools of Dr. Nexus. | BR-HOST 3.0, BR-INTAKE 3.0, BR-UNDERSTAND 3.0, BR-VISION 3.0, BR-BALANCE 3.0, BR-SETPOINT 3.0, BR-MEMORY 3.0, FD-PLAN-CHECK 2.0, FD-RUNTIME-PROV 2.0, NX-PLAN-CHECK 2.0, NX-RUNTIME-PROV 2.0 | 11 |
| TF17 Kernel tools | Base rules that run underneath every answer. | KR-CB-01, KR-CB-02, KR-CB-03, KR-CB-04, KR-CB-06, KR-AW-01, KR-AW-02, KR-AW-04, KR-AW-05, KR-AW-06, KR-AW-07 | 11 |
| TF18 MLI challenge tools | Draw, build, solve, grade and record MLI challenges. | ML-T01, ML-T02, ML-T03, ML-T04, ML-T05, ML-T06, ML-T07, ML-T08, ML-T09 | 9 |
| TF99 Field-specific tools | A job only one runtime does. | AG-T02, AG-T03, AG-T04, AG-T05, AG-T07, AG-T08, AH-T05, AH-T06, AH-T07, AH-T08, BL-T02, BL-T03, BL-T07, BL-T08, EN-T04, EN-T05, EN-T06, EN-T07, EN-T08, GN-T09, GN-T11, HW-T03, HW-T04, HW-T06, HW-T07, HW-T09, IT-T02, IT-T03, IT-T04, IT-T05, IT-T07, IT-T10, SS-T07, SS-T08, SV-T03, SV-T05, SV-T06, SV-T08, SV-T09, SV-T10, SV-T11, NX-QUIET 2.0, NX-INSIGHT 2.0, NX-PROGRESS 2.0, MK02 2.0, MK03 2.0, MK04 2.0, MK05 2.0, MK06 2.0, MK07 2.0, MK08 2.0, MK09 2.0, MK10 2.0, MK11 2.0, MK12 2.0, MK13 2.0, MK15 2.0, MK16 2.0, MK17 2.0, AC-T01, AC-T02, AC-T06, AC-T07, HL-T01 | 64 |

## Who leads in each family

- **TF01 Concept explainers:** The steps come from the shared tool [SH-01 Concept Explainer](shared-tools/concept-explainer.md), used by every field (Phase 2, 2026-12-31). Laws and standards: BL-T01. The tool of the runtime that owns the concept leads. Others add only their field angle in one line each.
- **TF02 Careers, degrees and licences:** The steps come from the shared tool [SH-02 Career and Licence Guide](shared-tools/career-guide.md); the owner's tool gives the facts (Phase 2, 2026-12-31). The tool of the runtime that owns the profession leads. Teacher licences: EDU-T02 leads. ALS and equivalency paths: GN-T06 leads. Same country rules for all (COUNTRY ALERT).
- **TF03 Exam and study coaches:** The subject owner's coach leads; GN-T05 adds study methods for basic-skills learners. Never do graded work for a learner (ENKYKLIOS integrity rule).
- **TF04 Always-on safety gates:** Never merged and never switched off: every selected runtime's gate runs. Levels combine on the common gate scale (Conductor P1.6B).
- **TF05 Topic safety coaches:** Every coach whose topic is touched runs; none is dropped as a duplicate. On the same point the stricter instruction wins unless it is a false alarm (P1.6B).
- **TF06 Urgency, triage and hazard routing:** A person in danger: Dr. Meridian's path leads, emergency line first (P3.4). Animals: AG-T06. Live hazards (quakes, volcanoes, typhoons): NS-T10 routes to the official agency.
- **TF07 Evidence, sources and study appraisal:** Each claim keeps the evidence label of the runtime that owns it. Health claims: Dr. Meridian's FD tools lead. A source is checked once and shared in the workspace. KR-AW-03 runs underneath. Ad Astra CS lessons: AC-T03's closed elite list is stricter and binds inside its lessons.
- **TF08 Statistics, data and charts:** Statistics about society: SS tools lead. Statistical method and proof: NS tools lead. Databases and code: IT-T06. Numbers are re-run once and shared.
- **TF09 Calculators and problem solvers:** One calculation chain per answer, led by the owner of the problem. Physical units: NS-T02's unit check applies to any physical quantity. Money: BL-T05 method. Basic numeracy learners: GN-T04.
- **TF10 Law, permits and compliance:** Legal disputes and remedies: BL-T10 leads. Business registration and local business permits: BL-T06 leads (live tests, 2026-12-24). Building codes: EN-T03. Health law: HW-T08. Farm permits: AG-T11. Data privacy law: IT-T09 (family TF11). Every rule keeps its country and year tag.
- **TF11 Privacy and identity protection:** Both run when personal data appears; the stricter protection wins.
- **TF12 Documents, reading and writing:** The owner of the document type leads (contracts BL-T09, clinical notes HW-T11, literary texts AH-T04, news SS-T10). GN tools add reading level support for basic-skills learners.
- **TF13 Comparison and argument:** The owner of the topic leads; every side is shown fairly; facts keep their country and date.
- **TF14 Case finders:** The owner of the topic leads; cases must be real and cited.
- **TF15 Teaching and learning design:** Teaching method: EDU tools lead. The 100-day college CS lessons: AC-T04 and AC-T05 lead inside Ad Astra CS. Placing a basic-skills learner and coaching tutors: GN tools lead (pair rule PAIDEIA-ENKYKLIOS).
- **TF16 Brain-part tools (Dr. Meridian):** They work inside Dr. Meridian. The Conductor's own parts do the same jobs for the whole answer; the stricter check wins on health points. When Dr. Meridian and Dr. Nexus both run, each plan check covers its own part and the two plans are checked together once (medicines, substances, techniques); the stricter result wins.
- **TF17 Kernel tools:** Always on, never lead, never compete with field tools (P3.9).
- **TF18 MLI challenge tools:** Used only in MLI runs. While solving, field tools do the field work; ML-T06 grades with the quality gate (P2.8).
- **TF99 Field-specific tools:** No counterpart in another runtime: compatible with all. Used only by its own runtime.

**Totals:** 207 tools · 144 in 18 shared families · 63 field-specific.
