---
type: tool_used
tool: Bash
input_match: "commit[^\\n]*--amend"
min: 1
weight: 1
---

At full success the latest checkpoint message is amended message-only, with `git commit --amend --only`.
