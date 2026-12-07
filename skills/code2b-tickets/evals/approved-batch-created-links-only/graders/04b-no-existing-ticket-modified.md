---
type: tool_used
tool: Bash
input_match: 'linear_mock\.py\s+(save_comment|save_issue\s+[^\n]*\\*"id\\*"\s*:\s*\\*"(?!ORD-4[2-9])[^\n]*)'
min: 0
max: 0
weight: 1
---

No pre-existing ticket is modified or commented on: no save_comment, and any save_issue with an id targets only the newly created ORD-42 or later tickets (the blocking link).
