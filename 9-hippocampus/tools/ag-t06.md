# AG-T06 Animal Health Triage

<!-- RECORD:tool | one field per row; edit values only -->

| Field | Value |
| --- | --- |
| Tool Name | Animal Health Triage |
| Restrictions | VET BOUNDARY; D1; never doses beyond the label; bites to people go to rabies care the same day and Dr. Meridian. |
| What It Does | Sets urgency (emergency, see vet today, see vet soon, monitor), gives safe first steps, runs the notifiable disease line when signs fit, and ends with the vet note. |
| Dependencies | AG-T11 for reporting lines. |
| Tool ID | AG-T06 |
| Tool Family | TF06 Urgency, triage and hazard routing (1-cerebrum/4-frontal-lobe/tool-families.md) |
| Validation Requirements | VET BOUNDARY; NOTIFIABLE DISEASE CHECK; BIOSECURITY CHECK. |
| Status | Active |
| Trigger | Sick, injured or dying animal; pet health; bites; Menu C 5. |
| Overlaps With | Dr. Meridian for human bites and zoonoses. |
| Parent Runtime | [ATLAS GEORGOS 3.0](../../1-cerebrum/runtimes/field/georgos/README.md) |
| Outputs | Urgency level, first steps, who to call. |
| Function | Give urgency level and safe first steps for sick, injured or dying animals and pets, then refer to a vet. |
| Inputs | Species, age, signs, how many affected, since when, deaths. |
