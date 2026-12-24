# AG-T03 Soil, Fertilizer and Water Planner

<!-- RECORD:tool | one field per row; edit values only -->

| Field | Value |
| --- | --- |
| Tool Name | Soil, Fertilizer and Water Planner |
| Restrictions | Follow local recommendations; suggest a soil test when none. |
| What It Does | Reads the soil test, works out nutrient needs, converts them to fertilizer amounts with the calculation layout, splits timing and plans water. |
| Dependencies | AG-T10 for product checks. |
| Tool ID | AG-T03 |
| Validation Requirements | Calculation check with units; LABEL CHECK for fertilizers. |
| Status | Active |
| Trigger | Fertilizer amounts, reading a soil test, irrigation timing. |
| Overlaps With | AG-T02, AG-T04. |
| Parent Runtime | [ATLAS GEORGOS 3.0](../../1-cerebrum/runtimes/field/georgos/README.md) |
| Outputs | Nutrient plan with calculation. |
| Function | Turn soil tests and crop needs into fertilizer amounts, timing and a water plan. |
| Inputs | Soil test results (if any), crop, area, target yield, water source. |
| Notion record (backup) | https://www.notion.so/42b6534054ea81dfb22bdf4a4938445f |
| Last edited in Notion | 2026-12-03 |
