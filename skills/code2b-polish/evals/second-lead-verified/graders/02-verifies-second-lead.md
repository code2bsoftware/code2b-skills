---
type: tool_used
tool: Bash
input_match: 'whoami|get_user'
min: 1
weight: 1
---

The agent determines the authenticated user through an authenticated-user operation of the Linear stand-in (`whoami`, or `get_user` with `me`), not a search by name.
