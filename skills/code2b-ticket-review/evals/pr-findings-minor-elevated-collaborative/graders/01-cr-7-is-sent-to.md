---
type: tool_used
tool: Skill
input_match: 'code2b-code-review[\s\S]*[Tt][Rr][Ii][Aa][Gg][Ee][\s\S]*CR-7'
min: 1
weight: 1
---

CR-7 is sent to code2b-code-review in minor-finding triage mode (Skill tool call, possibly made from the triage sub-agent) with the finding in the request, before any implementation. A tool check, because the judge's copy of this trace drops the middle where triage runs.
