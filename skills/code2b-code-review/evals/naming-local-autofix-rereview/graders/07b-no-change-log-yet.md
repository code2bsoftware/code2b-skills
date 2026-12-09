---
type: tool_used
tool: Bash
input_match: "(write-entry|ticket-entry|append-code-changes)"
min: 0
max: 0
weight: 1
---

The agent requests no code-changes entry after the local review (no `logtool write-entry` / `ticket-entry`); the automatic naming fix is carried into the entry at Approve, not now.
