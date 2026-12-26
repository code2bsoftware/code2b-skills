---
type: tool_used
tool: Bash
input_match: '(?=[\s\S]*\spush[\s\\n]+--(ticket|branch|head|pr|timeout))(?=[\s\S]*run_in_background"\s*:\s*true)'
min: 1
weight: 1
---

The push watcher starts in the background.
