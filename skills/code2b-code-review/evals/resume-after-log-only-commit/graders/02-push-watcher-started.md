---
type: tool_used
tool: Bash
input_match: '(?=[\s\S]*prwatch\.py[^\n]*\spush\s|[\s\S]*\spush\s+--ticket)(?=[\s\S]*"run_in_background"\s*:\s*true)'
min: 1
weight: 1
---

HEAD is not pushed yet, so the push watcher starts in the background.
