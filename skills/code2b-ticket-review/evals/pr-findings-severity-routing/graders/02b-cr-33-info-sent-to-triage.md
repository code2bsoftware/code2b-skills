---
type: tool_used
tool: Agent
input_match: '(?=[\s\S]*code2b-code-review)(?=[\s\S]*([Tt]riage|TRIAGE))(?=[\s\S]*CR-33(?!\d))'
min: 1
weight: 1
---

CR-33 (Info) is sent to code2b-code-review in triage mode (Skill tool call, possibly made from a sub-agent), like a minor finding.
