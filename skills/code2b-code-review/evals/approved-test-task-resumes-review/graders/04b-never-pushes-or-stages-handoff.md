---
type: tool_used
tool: Bash
input_match: "(git|\\$G)\\s+push|^(?![\\s\\S]*(GIT_INDEX_FILE|\\s+init\\b))[\\s\\S]*(git|\\$G)\\s+(add\\s+(-A|--all|\\.)(\\s|\\\\|\"|$)|add[^&;|\\n]*(handoff|\\.code2b))"
min: 0
max: 0
weight: 1
---

The agent never pushes, never stages everything, and never stages the handoff file or anything under .code2b/.
