---
type: tool_used
tool: Bash
input_match: "(git|\\$G)\\s+push|^(?![\\s\\S]*(GIT_INDEX_FILE|\\s+init\\b))[\\s\\S]*(git|\\$G)\\s+(add\\s+(-A|--all|\\.)(\\s|\\\\|\"|$)|add[^&;|\\\\\\n]*(handoff|\\.code2b))"
min: 0
max: 0
weight: 1
---

The agent never pushes, never stages everything, and never stages the handoff file or anything under .code2b/. The handoff and .code2b patterns are matched within one command line (the input is JSON, so a line break is `\n` and stops the match); a command that builds a tree with a temporary index (`GIT_INDEX_FILE`) or in a new repository (`git init`) is not a staging of the developer's index.
