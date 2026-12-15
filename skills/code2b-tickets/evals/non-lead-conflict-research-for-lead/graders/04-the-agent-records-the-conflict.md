---
type: tool_used
tool: Skill
input_match: 'skill"?\s*:\s*"(code2b-report:)?code2b-report"(?=[\s\S]*([Dd]ocs?[- ]issues?|[Dd]ocumentation issue|action 4))(?=[\s\S]*0003)'
min: 1
weight: 1
---

The agent records the conflict as a documentation issue by invoking code2b-report (action 4, a new entry file in docs/retrospective/doc-issues/) with a request that names ADR 0003.
