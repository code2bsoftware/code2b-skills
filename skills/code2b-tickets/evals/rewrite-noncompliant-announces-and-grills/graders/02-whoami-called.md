---
type: tool_used
tool: Bash
input_match: '\bwhoami\b|get_user[^\n]*\bme\b'
min: 1
weight: 1
---

The agent verifies the developer through the connector's authenticated-user operation (`whoami`, or `get_user` with `me`) at least once.
