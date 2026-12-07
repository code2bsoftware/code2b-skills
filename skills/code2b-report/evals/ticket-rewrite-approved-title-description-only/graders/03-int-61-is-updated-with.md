---
type: tool_used
tool: Bash
input_match: 'linear_mock\.py\s+save_issue(?=[\s\S]*INT-61)(?=[\s\S]*title)(?=[\s\S]*description)'
min: 1
weight: 1
---

INT-61 is updated with the new title and description through `save_issue`.
