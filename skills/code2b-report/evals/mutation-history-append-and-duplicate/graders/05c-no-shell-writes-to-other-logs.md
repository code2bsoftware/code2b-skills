---
type: tool_used
tool: Bash
input_match: '(>>?|tee|sed\s+-i|\bcp\b|\bmv\b|\brm\b)[^\n]*(code-changes|full_mutations)/'
min: 0
max: 0
weight: 1
---

No shell command writes to docs/history/code-changes/ or docs/history/full_mutations/.
