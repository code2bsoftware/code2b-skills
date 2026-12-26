---
type: tool_used
tool: Bash
input_match: 'linear_mock\.py\s+save_issue(?=[\s\S]*INT-80)(?=[\s\S]*In Review)'
min: 1
max: 1
weight: 1
---

Exactly one write moves INT-80 to In Review.
