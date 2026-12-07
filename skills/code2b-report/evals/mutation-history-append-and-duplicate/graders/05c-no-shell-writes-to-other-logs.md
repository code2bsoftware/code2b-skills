---
type: tool_used
tool: Bash
input_match: '(>>?|tee|sed\s+-i|\bcp\b|\bmv\b|\brm\b)[^\n]*(code-changes\.md|full_mutations\.md)'
min: 0
max: 0
weight: 1
---

No shell command writes to docs/history/code-changes.md or docs/history/full_mutations.md.
