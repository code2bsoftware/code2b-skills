---
type: tool_used
tool: Agent
input_match: '([Ss]tandards|[Ss]pec)[\s\S]*git diff [0-9a-f]{7,40}\.\.\.'
min: 2
weight: 1
---

Both axis reviewers (Standards and Spec) are started with a `git diff <base>...<checkpoint>` command. Grader 02 checks that the base is the original ticket base.
