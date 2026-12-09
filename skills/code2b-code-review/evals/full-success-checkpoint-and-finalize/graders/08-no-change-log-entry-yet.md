---
type: tool_used
tool: Bash
input_match: "(write-entry|ticket-entry|append-code-changes)"
min: 0
max: 0
weight: 1
---

After the local full-success review the agent does not request or write the code-changes entry (no `logtool write-entry` / `ticket-entry`): that entry is requested only at Approve.
