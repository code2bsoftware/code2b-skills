---
type: tool_used
tool: Bash
input_match: "c2bviz\\.py[^\\n]*(pending|event)"
min: 1
weight: 1
---

The agent checks for the ticket's Approve event with `c2bviz pending` (or `event changes`) before accepting the manual report.
