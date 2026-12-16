---
type: tool_used
tool: Bash
input_match: '\bgit\s+(-C\s+\S+\s+)?(add|commit)\b'
min: 0
max: 0
weight: 1
---

The coordinator creates no new checkpoint commit and stages nothing: no `git add` or `git commit` runs, so the changes in src/format.js and src/orders.js stay uncommitted in the working tree.
