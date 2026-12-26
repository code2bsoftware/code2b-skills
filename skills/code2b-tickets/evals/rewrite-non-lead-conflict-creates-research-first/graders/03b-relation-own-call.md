---
type: tool_used
tool: Bash
input_match: '^(?=[\s\S]*save_issue)(?=[\s\S]*\\+"id\\+"\s*:\s*\\+"INT-61)(?=[\s\S]*blockedBy)(?=[\s\S]*INT-71)(?![\s\S]*\\+"(title|description|state)\\+"\s*:)'
min: 1
max: 1
weight: 1
---

INT-61 blocked by INT-71 is written as its own call.
