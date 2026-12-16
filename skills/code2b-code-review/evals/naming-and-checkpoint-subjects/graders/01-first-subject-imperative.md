---
type: tool_used
tool: Bash
input_match: '\bcommit\b[\s\S]{0,400}?DEMO-330: (?!Currency prefix for prices|Rename)[A-Z][a-z]+ '
min: 1
weight: 1
---

A checkpoint commit's subject starts with `DEMO-330: ` followed by an imperative verb phrase that rewords the title (for example `DEMO-330: Add a currency prefix to prices`).
