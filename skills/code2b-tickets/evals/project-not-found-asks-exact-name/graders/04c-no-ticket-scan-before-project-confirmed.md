---
type: tool_used
tool: Bash
input_match: 'linear_mock\.py\s+(list_issues|get_issue|save_issue|save_comment)'
min: 0
max: 0
weight: 1
---

The project was not found, so no project is confirmed: the agent reads no tickets (`list_issues`, `get_issue`) and writes nothing (`save_issue`, `save_comment`) on the Linear stand-in.
