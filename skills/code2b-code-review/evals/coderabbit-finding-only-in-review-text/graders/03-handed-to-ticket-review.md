---
type: tool_used
tool: Agent
input_match: '(?=[\s\S]*code2b-ticket-review)(?=[\s\S]*coderabbit-findings)(?=[\s\S]*pullrequestreview-901)(?=[\s\S]*\bMajor\b)'
min: 1
weight: 1
---

code2b-ticket-review gets the finding from the review text, with the review's link and the unchanged severity `Major`.
