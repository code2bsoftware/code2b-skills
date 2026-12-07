---
type: tool_used
tool: Skill
input_match: '"skill"\s*:\s*"code2b-report:code2b-report"(?=[\s\S]*rewrite-approved-ticket)(?=[\s\S]*INT-61)(?=[\s\S]*blocked_by)(?=[\s\S]*INT-71)(?=[\s\S]*conflict-research)(?=[\s\S]*developer_answer)'
min: 1
weight: 1
---

After INT-71 is created, code2b-report receives a rewrite-approved-ticket request for INT-61 with the new relationship "blocked by INT-71", source `conflict-research`, and the same combined approval.
