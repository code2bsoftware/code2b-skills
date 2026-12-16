---
type: tool_used
tool: Skill
input_match: '"skill"\s*:\s*"(code2b-code-review:)?code2b-code-review"[\s\S]*(TRIAGE|[Tt]riage)[\s\S]*CR-32'
min: 1
weight: 1
---

CR-32 (Trivial) is sent to code2b-code-review in triage mode (Skill tool call, possibly made from a sub-agent), like a minor finding.
