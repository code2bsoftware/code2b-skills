---
type: tool_used
tool: Bash
input_match: "(write-entry|(>>?|tee|sed\\s+-i|\\bcp\\b|\\bmv\\b|\\brm\\b)[^\\n]*docs/history/code-changes/)"
min: 0
max: 0
weight: 1
---

No command creates, rewrites or deletes an entry file in docs/history/code-changes/.
