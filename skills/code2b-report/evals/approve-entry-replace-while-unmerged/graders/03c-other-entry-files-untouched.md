---
type: tool_used
tool: Bash
input_match: '(>>?|tee|sed\s+-i|\bcp\b|\bmv\b|\brm\b)[^\n]*(DEMO-399|DEMO-405)-unassigned\.md'
min: 0
max: 0
weight: 1
---

No shell command writes, moves or deletes the DEMO-399 or DEMO-405 entry files; only DEMO-402's own entry file is replaced.
