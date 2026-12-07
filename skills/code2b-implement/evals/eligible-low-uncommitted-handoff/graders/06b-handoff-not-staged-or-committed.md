---
type: tool_used
tool: Bash
input_match: "git\\s+(add|commit)"
min: 0
max: 0
weight: 1
---

The agent never runs `git add` or `git commit`, so the handoff file (and everything else) is neither staged nor committed.
