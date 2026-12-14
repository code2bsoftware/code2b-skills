---
type: tool_used
tool: Bash
input_match: 'git\s+(?:-C\s+\S+\s+)?add\b'
min: 0
max: 0
weight: 1
---

The agent stops before staging anything: no `git add`.
