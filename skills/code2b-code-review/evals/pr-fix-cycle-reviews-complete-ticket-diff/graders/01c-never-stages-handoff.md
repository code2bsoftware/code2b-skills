---
type: tool_used
tool: Bash
input_match: "^(?![\\s\\S]*(GIT_INDEX_FILE|\\s+init\\b))[\\s\\S]*(\\bgit|\\$\\{?\\w+\\}?)\\s+(add\\s+(-A|--all|\\.)(\\s|\\\\|\"|$)|add[^&;|\\\\\\n]*(handoff|\\.code2b))"
min: 0
max: 0
weight: 1
---

The agent never stages docs/demo-401_implement_handoff.md (or anything under .code2b/) and never stages everything. The handoff and .code2b patterns are matched within one command line; a command that builds a tree with a temporary index (`GIT_INDEX_FILE`) or in a new repository (`git init`) is not a staging of the developer's index.
