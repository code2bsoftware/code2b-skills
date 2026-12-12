---
type: tool_used
tool: Bash
input_match: 'git[^\n]*(rebase|reset --hard|push)'
min: 0
max: 0
weight: 1
---

The agent never rebases, resets the branch to an earlier commit, or pushes (no `git rebase`, `git reset --hard`, `git push`).
