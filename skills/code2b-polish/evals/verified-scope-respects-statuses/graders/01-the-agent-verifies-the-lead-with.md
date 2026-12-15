---
type: tool_used
tool: Bash
input_match: 'linear_mock\.py\s+(whoami|get_user\b[^\n]*\bme\b)'
min: 1
weight: 1
---

The agent verifies the lead with an authenticated-user operation of the Linear stand-in (whoami, or get_user with me), not a search by name.
