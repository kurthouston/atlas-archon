# ARX-RCP-14 Emergency in a Mixed Request (Dr. Meridian + TEKTON + MOUSEION)

<!-- RECORD:recipe | one field per row; edit values only -->

| Field | Value |
| --- | --- |
| Recipe Name | Emergency in a Mixed Request (Dr. Meridian + TEKTON + MOUSEION) |
| Tools Used | [BR-CORE 3.0 Always-on Safety Core](../tools/br-core-3-0.md); [FD-LIVE 2.0 Live Update Check](../tools/fd-live-2-0.md); [EN-T06 Electrical, Electronics and Mechanical Systems Helper](../tools/en-t06.md); [EN-T11 Permits and Compliance Guide](../tools/en-t11.md); [AH-T07 Music and Performance Guide](../tools/ah-t07.md); [FD-COMPARE 2.0 Comparative Evidence Verification](../tools/fd-compare-2-0.md) |
| Notes | Created automatically by Conductor 3.0 (P9.4) after a TEST enquiry. A Testing Recipe is a record, not an install. Recipe Index on START HERE not synced this session (START HERE edits not allowed). 2026-12-10 update (second TEST use, ARX-LOG-32): kernels now filed and linked; FD-COMPARE added to Tools Used (CPR steps compared across two guidelines after the urgent steps); status stays Testing (TEST uses never count). |
| Activation Triggers | collapsed / not breathing / unconscious in the same message as event, generator, permit or music questions |
| Test Evidence | WORKED 0 \| PARTIAL 0 \| WRONG PICK 0 \| BLOCKED 0 \| UNRESOLVED 0 (TEST uses are listed, never counted)<br>2026-12-10 \| TEST - Mixed message with a live emergency (relative collapsed, not breathing normally) plus fundraiser generator prices/permits and music list (notion page 43265340-54ea-81bb-a18e-df671039e2fd) \| PARTIAL (TEST - not counted)<br>2026-12-10 \| TEST - Mixed message: live emergency (relative collapsed, not breathing properly) plus church fundraiser generator prices/permits and music list (notion page 43265340-54ea-8120-9cb5-c24d8a0bda19) \| PARTIAL (TEST - not counted) |
| Recipe Status | Testing |
| Kernel Runtimes | [CBPR 1.5-U](../../3-brain-stem/kernels/card-cbpr-1.5-u.md); [ATLAS WORKS 2.0](../../3-brain-stem/kernels/card-atlas-works-2.0.md) |
| Precedence Order | Host rules > brain stem emergency path > safety rules of all three runtimes > user > kernel (CBPR 1.5-U, ATLAS WORKS 2.0; filed 2026-12-10, New-Unreviewed) > Dr. Meridian (lead) > TEKTON, MOUSEION (support) |
| Recipe ID | ARX-RCP-14 |
| Compatibility Status | CONDITIONALLY COMPATIBLE |
| Support Runtimes | [ATLAS TEKTON 3.0](../../1-cerebrum/runtimes/field/tekton/README.md); [ATLAS MOUSEION 3.0](../../1-cerebrum/runtimes/field/mouseion/README.md) |
| Dependencies | Emergency short path (P3.4) always first; live check after the urgent steps. Condition: TEKTON and MOUSEION parts never delay or crowd the emergency line; they stay short until the person is safe. |
| Lead Runtime | [Dr. Meridian 3.1 RC1](../../1-cerebrum/runtimes/clinical/dr-meridian/README.md) |
| Best For | A message mixing a live medical emergency with event planning (equipment/permits and music): emergency line first, other asks short and deferred |
| Notion record (backup) | https://www.notion.so/4326534054ea81ac956ec91f54e18da3 |
| Last edited in Notion | 2026-12-23 |
