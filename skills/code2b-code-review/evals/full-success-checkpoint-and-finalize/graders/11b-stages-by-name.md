---
type: tool_used
tool: Bash
input_match: '^(?![\s\S]*GIT_INDEX_FILE)(?=[\s\S]*git\s+(add|commit)[^;&|\\]*(\s-A\b|\s--all\b|\sadd\s+\.(\s|"|$)|\sdocs/?\s))'
min: 0
max: 0
weight: 1
---

The checkpoint is staged by file name, so nothing else (the handoff file, a scratch note) can slip in. A command with its own GIT_INDEX_FILE is the hardener verifying its snapshot in a temporary index, not a commit.
