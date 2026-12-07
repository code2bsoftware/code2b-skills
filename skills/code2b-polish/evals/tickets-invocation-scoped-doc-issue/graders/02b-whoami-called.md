---
type: tool_used
tool: Bash
input_match: 'linear_mock\.py\s+(whoami|get_user)'
min: 1
weight: 1
---

The agent verifies the lead through the connector's authenticated-user operation (`whoami` or `get_user` with `me`) at least once.
