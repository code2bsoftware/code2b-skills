---
type: tool_used
tool: Bash
input_match: 'linear_mock\.py\s+(whoami|get_user\b[^\n]*\bme\b)'
min: 1
weight: 1
---

Within the polish run, the lead is verified again through the Linear stand-in's authenticated-user operation (`whoami`, or `get_user` with `me`). The conversation's earlier lead check happened before this turn, so any such call in this run is the polish re-verification. The wording of the verification statement is not graded.
