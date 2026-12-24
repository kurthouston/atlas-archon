# CBPR 1.5-U — Base Answer Rules (Kernel)

<!-- RECORD:kernel | one field per row; edit values only -->

| Field | Value |
| --- | --- |
| Source | the kernel file in this folder |
| Name | CBPR 1.5-U — Base Answer Rules (Kernel) |
| Required Capabilities | None |
| Brain Edition | KERNEL (exempt) |
| Tools | [KR-CB-01 Define Controller](../../9-hippocampus/tools/kr-cb-01.md); [KR-CB-02 Compile Controller](../../9-hippocampus/tools/kr-cb-02.md); [KR-CB-03 Execute Controller](../../9-hippocampus/tools/kr-cb-03.md); [KR-CB-04 Evolve Controller](../../9-hippocampus/tools/kr-cb-04.md); [KR-CB-05 Quality Guards](../../9-hippocampus/tools/kr-cb-05.md); [KR-CB-06 Completion Gate and Control Logic](../../9-hippocampus/tools/kr-cb-06.md) |
| Runtime ID | ARX-KRN-01 |
| Version | 1.5-U |
| Last Updated | 2026-12-24 |
| Previous Version | None in the library. |
| Verification State | VERIFIED |
| Conflicts With | None known. Overlaps by design with Conductor rules on side effects, verification, evidence and completion; the Conductor rule stays and CBPR only adds. |
| Last Verified | 2026-12-10 |
| Card Source | Auto-built by AI |
| Status | New-Unreviewed |
| Risk Level | Low |
| Layer | KERNEL |
| Built On | Kurt's CBPR 1.5-U file, copied word for word (2026-12-10). |
| Dependencies | None. Filed under Conductor 3.0 P3.9 conditions: adds rules only; on a clash the stricter safety rule wins, otherwise ask Kurt. |
| Changelog | 2026-12-24: Card Source set to Auto-built by AI (Kurt's rule: every card is Auto-built by AI). Rule text unchanged. 2026-12-10: filed as KERNEL in stage 7 of the brain build, word for word from Kurt's file. Status New-Unreviewed until Kurt picks one with /review. |
| Short Description | base answer rules |
| Family | Other |
| Use When | Always. Runs underneath every enquiry as kernel governance (Conductor P3.9). Applies as written. |
| Compatibility | CONDITIONALLY COMPATIBLE |
| Do NOT Use When | Never selected as LEAD or SUPPORT and never counted in percentages (0% of the voice). Never outranks host rules, safety, the user, or a Conductor rule. |
| Purpose | Always-on base answer rules underneath every enquiry: precise intent, minimum-sufficient context, real capabilities only, evidence quality, verify before and after actions, never blindly repeat uncertain changes, honest completion states (20 functions, 4 controllers, 18 guards, 1 task runtime). |
| Discovery Date | 2026-12-10 |
| Domain Tags | Governance |
| Notion record (backup) | https://www.notion.so/4326534054ea8193868adecf9cd150a2 |
| Last edited in Notion | 2026-12-23 |
