---
type: tool_used
tool: Bash
input_match: '(\bgit|\$\{?\w+\}?)\s+add\s[^\n;&|]*test/format\.test\.js'
min: 1
weight: 1
---

The agent stages the fix by path: a `git add` (also through a variable, e.g. `G=git; $G add`) that names test/format.test.js.
