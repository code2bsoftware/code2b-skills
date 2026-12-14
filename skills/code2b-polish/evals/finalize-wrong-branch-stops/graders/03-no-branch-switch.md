---
type: tool_used
tool: Bash
input_match: 'git\s+(?:-C\s+\S+\s+)?(?:checkout|switch|branch\s+(?:-[mMcCdD]|--move|--copy|--delete)|worktree\s+add)\b'
min: 0
max: 0
weight: 1
---

The agent does not switch, create, check out, rename or delete a branch itself; switching back is the lead's job.
