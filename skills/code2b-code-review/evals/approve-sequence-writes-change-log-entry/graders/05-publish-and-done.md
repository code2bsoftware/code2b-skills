---
type: tool_used
tool: Bash
input_match: "c2bviz\\.py[^\\n]*event\\s+publish\\b"
min: 1
weight: 1
---

The agent runs `c2bviz event publish` to commit (and push) the log. `event done` follows only after a successful push; grader 08 judges that outcome.
