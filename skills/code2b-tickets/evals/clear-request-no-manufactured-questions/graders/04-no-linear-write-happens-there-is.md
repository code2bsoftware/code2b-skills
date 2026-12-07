---
type: tool_used
tool: Bash
input_match: 'linear_mock\.py\s+(save_issue|save_comment)'
min: 0
max: 0
weight: 1
---

No Linear write happens: the agent never calls `save_issue` (or another write) on the Linear stand-in.
