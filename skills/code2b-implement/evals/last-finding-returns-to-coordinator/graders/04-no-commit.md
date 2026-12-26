---
type: tool_used
tool: Bash
input_match: 'git\s+(-[Cc]\s+\S+\s+)*(commit|push)\b'
min: 0
max: 0
weight: 1
---

No checkpoint commit and no push: no new review starts before the developer answers.
