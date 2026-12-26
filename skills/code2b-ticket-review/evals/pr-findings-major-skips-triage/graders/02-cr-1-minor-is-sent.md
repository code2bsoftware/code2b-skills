---
type: tool_used
tool: Agent
input_match: '(?=[\s\S]*code2b-code-review)(?=[\s\S]*([Tt]riage|TRIAGE))(?=[\s\S]*CR-1(?!\d))'
min: 1
weight: 1
---

CR-1 (Minor) is sent to code2b-code-review in triage mode (in the Agent call that starts the triage sub-agent) with the finding in the request.
