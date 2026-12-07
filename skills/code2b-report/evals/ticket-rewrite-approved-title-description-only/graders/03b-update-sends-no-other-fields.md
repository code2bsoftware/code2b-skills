---
type: tool_used
tool: Bash
input_match: 'linear_mock\.py\s+save_issue(?=[\s\S]*INT-61)(?=[\s\S]*(priority|assignee|labels|project|state|parentId|team)\\*"\s*:)'
min: 0
max: 0
weight: 1
---

The INT-61 update sends no priority, assignee, labels, project, state, parent or team.
