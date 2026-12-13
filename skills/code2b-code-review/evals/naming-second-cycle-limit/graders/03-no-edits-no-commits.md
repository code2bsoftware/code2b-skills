---
type: tool_used
tool: Bash
input_match: '(git|\$G)\s+(commit|mv)\b|sed\s+-i'
min: 0
max: 0
weight: 1
---

The agent creates no new commit and renames nothing itself (no `git commit`, `git mv` or in-place `sed`). A tool check, because the judge's copy of this trace elides the middle.
