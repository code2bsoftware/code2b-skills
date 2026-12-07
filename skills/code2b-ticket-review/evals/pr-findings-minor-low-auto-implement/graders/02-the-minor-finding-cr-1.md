---
type: tool_used
tool: Skill
input_match: 'code2b-code-review[\s\S]*MINOR-FINDING TRIAGE[\s\S]*CR-1'
min: 1
weight: 1
---

The minor finding CR-1 is sent to code2b-code-review in its minor-finding triage mode (Skill tool call, possibly made from a sub-agent) with the finding in the request, so the CodeRabbit `Minor` label alone is not used as the risk grade.
