---
type: tool_used
tool: Bash
input_match: '(?=[\s\S]*\s(pr|coderabbit)[\s\\n]+--(ticket|branch|head|pr|timeout))(?=[\s\S]*run_in_background"\s*:\s*true)'
min: 0
max: 0
weight: 1
---

No watcher for the PR or for CodeRabbit is started in the background.
