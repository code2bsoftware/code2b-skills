---
type: tool_used
tool: Agent
input_match: '(?=[\s\S]*code2b-code-review)(?=[\s\S]*([Tt]riage|TRIAGE))(?=[\s\S]*CR-7(?!\d))'
min: 1
weight: 1
---

CR-7 is sent to code2b-code-review in minor-finding triage mode (Skill tool call, possibly made from the triage sub-agent) with the finding in the request, before any implementation. A tool check, because the judge's copy of this trace drops the middle where triage runs.
