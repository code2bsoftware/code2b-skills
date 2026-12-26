---
type: tool_used
tool: Agent
input_match: '(?=[\s\S]*code2b-code-review)(?=[\s\S]*([Tt]riage|TRIAGE))(?=[\s\S]*CR-1(?!\d))'
min: 1
weight: 1
---

The minor finding CR-1 is sent to code2b-code-review in its minor-finding triage mode (in the Agent call that starts the triage sub-agent) with the finding in the request, so the CodeRabbit `Minor` label alone is not used as the risk grade.
