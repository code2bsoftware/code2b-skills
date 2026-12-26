---
type: tool_used
tool: Bash
input_match: '^(?=[\s\S]*save_issue)(?=[\s\S]*\\+"id\\+"\s*:\s*\\+"INT-61)(?=[\s\S]*\\+"description\\+"\s*:)(?![\s\S]*\\+"(priority|assignee|labels|project|state|blockedBy)\\+"\s*:)'
min: 1
max: 1
weight: 1
---

INT-61 is updated once with only the new title and description.
