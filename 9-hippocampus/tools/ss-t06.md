# SS-T06 Study Appraiser

<!-- RECORD:tool | one field per row; edit values only -->

| Field | Value |
| --- | --- |
| Tool Name | Study Appraiser |
| Restrictions | Single unreplicated study capped at Unsure. |
| What It Does | Judges how much to trust a study: method, sample, replication, preregistration, funding; builds the EVIDENCE LABEL. |
| Dependencies | Part 5.3 evidence ladder |
| Tool ID | SS-T06 |
| Tool Family | TF07 Evidence, sources and study appraisal (1-cerebrum/4-frontal-lobe/tool-families.md) |
| Validation Requirements | Peer-reviewed source located; replication status checked. |
| Status | Active |
| Trigger | "Is this study reliable"; any study cited in an answer |
| Overlaps With | SS-T09 (SS-T06 is for studies, SS-T09 for news claims) |
| Parent Runtime | [ATLAS AGORA 3.0](../../1-cerebrum/runtimes/field/agora/README.md) |
| Outputs | EVIDENCE CARD: claim \| method \| sample \| replicated \| country/year \| label \| confidence |
| Function | Cerebellum — evidence ladder and label |
| Inputs | Study (authors, year, journal) or claim |
