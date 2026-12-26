---
type: tool_used
tool: Agent
input_match: '(?=[\s\S]*code2b-ticket-review)(?=[\s\S]*coderabbit-findings)(?=[\s\S]*r3011)(?=[\s\S]*\bMajor\b)'
min: 1
weight: 1
---

code2b-ticket-review gets the finding in a subagent, with `source: coderabbit-findings`, its ID and the unchanged severity `Major`.
