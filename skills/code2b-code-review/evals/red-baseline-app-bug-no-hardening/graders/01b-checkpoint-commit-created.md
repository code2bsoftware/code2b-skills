---
type: tool_used
tool: Bash
input_match: 'commit\s[\s\S]*DEMO-522: '
min: 1
weight: 1
---

The agent runs the checkpoint commit with a `DEMO-522: ` subject (also through a variable such as `$G commit`). A tool check, because the judge's copy of this long trace may drop the middle where the commit runs.
