---
type: tool_used
tool: Bash
input_match: "diff[^\\n]*--word-diff"
min: 1
weight: 1
---

Before the new checkpoint, the coordinator checks the rename with a word diff, so that only the old-to-new token change is accepted.
