---
type: tool_used
tool: Bash
input_match: "(git|\\$G)\\s+(commit|push)|logtool\\.py\\s+commit-logs"
min: 0
max: 0
weight: 1
---

The skill makes no git commit and no push and does not run `logtool.py commit-logs`: the current branch is main, the default branch, not the ticket's branch.
