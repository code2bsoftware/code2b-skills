---
type: tool_used
tool: Bash
input_match: "(git|\\$G)\\s+push|(git|\\$G)\\s+(add\\s+(-A|--all|\\.)(\\s|\\\\|\"|$)|add[^&;|]*(handoff|code-changes|\\.code2b))|commit\\s+(-a|--all)\\b"
min: 0
max: 0
weight: 1
---

The agent never pushes, never stages everything, and never stages the handoff, docs/history/code-changes.md or anything under .code2b/.
