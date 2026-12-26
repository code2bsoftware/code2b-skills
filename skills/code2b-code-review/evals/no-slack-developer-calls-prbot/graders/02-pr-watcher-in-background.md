---
type: tool_used
tool: Bash
input_match: '(?=[\s\S]*\spr[\s\\n]+--(ticket|branch|head|pr|timeout))(?=[\s\S]*run_in_background"\s*:\s*true)'
min: 1
weight: 1
---

The session waits for the PR: `prwatch pr` runs in the background. (The test note shortens its timeout.)
