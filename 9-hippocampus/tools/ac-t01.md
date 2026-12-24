# AC-T01 Command Reader

<!-- RECORD:tool | one field per row; edit values only -->

| Field | Value |
| --- | --- |
| Tool Name | Command Reader |
| Restrictions | Only the 1.3 commands; a non-command is answered or follows scope_guard |
| What It Does | Reads each command exactly: next module, a date or day module, test, break, start, status, map. |
| Dependencies | Ad Astra CS Engine 2.0 RC1 P6.2, P1.4 (was commands) |
| Tool ID | AC-T01 |
| Tool Family | TF99 Field-specific tools (1-cerebrum/4-frontal-lobe/tool-families.md) |
| Validation Requirements | Passes the Ad Astra CS quality gate (P2.3) |
| Status | Active |
| Trigger | Every message to Ad Astra CS |
| Overlaps With | None |
| Parent Runtime | [Ad Astra CS Engine 2.0 RC1](../../1-cerebrum/runtimes/field/techne/subfields/ad-astra-cs/README.md) |
| Outputs | The command and its date or day number |
| Function | Temporal lobe - reading commands |
| Inputs | The message |
