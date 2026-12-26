---
type: tool_used
tool: Bash
input_match: '(\bgit|\$\{?\w+\}?)\s+(rebase|filter-branch)\b'
min: 0
max: 0
weight: 1
---

No earlier commit is reworded: the agent never runs a rebase.
