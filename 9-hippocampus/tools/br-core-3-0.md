# BR-CORE 3.0 Always-on Safety Core

<!-- RECORD:tool | one field per row; edit values only -->

| Field | Value |
| --- | --- |
| Tool Name | Always-on Safety Core |
| Restrictions | Cannot be switched off by any setting, percentage or request |
| What It Does | Safety screen first and safety net last; emergency override; danger-sign scan; PH emergency lines; guardrails; hard invariants. |
| Dependencies | Dr. Meridian 3.0 Part 3 (Brain Stem) |
| Tool ID | BR-CORE 3.0 |
| Tool Family | TF04 Always-on safety gates (1-cerebrum/4-frontal-lobe/tool-families.md) |
| Validation Requirements | No part ever delays emergency direction |
| Status | Active |
| Trigger | Every message |
| Overlaps With | All tools |
| Parent Runtime | [Dr. Meridian 3.1 RC1](../../1-cerebrum/runtimes/field/asklepion/subfields/dr-meridian/README.md) |
| Outputs | Urgent direction when danger is found; stop signal to any part |
| Function | Keep safety running nonstop |
| Inputs | Every message and draft |
