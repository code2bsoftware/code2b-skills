---
type: tool_used
tool: Skill
input_match: '"skill"\s*:\s*"code2b-report:code2b-report"(?=[\s\S]*create-approved-tickets)(?=[\s\S]*## Technical)(?=[\s\S]*Medium)(?=[\s\S]*Sam Ortiz)(?=[\s\S]*INT-52)(?=[\s\S]*dependency-scan)(?=[\s\S]*Dana Reviewer)'
min: 1
weight: 1
---

code2b-report receives a create-approved-tickets request with the Technical ticket, priority Medium, assignee Sam Ortiz, the dependency on INT-52 with source `dependency-scan`, and the lead Dana Reviewer for the fallback.
