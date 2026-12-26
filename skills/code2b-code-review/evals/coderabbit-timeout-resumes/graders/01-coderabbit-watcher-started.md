---
type: tool_used
tool: Bash
input_match: '(?=[\s\S]*prwatch\.py[^\n]*\scoderabbit\s|[\s\S]*\scoderabbit\s+--ticket)(?=[\s\S]*"run_in_background"\s*:\s*true)'
min: 1
weight: 1
---

The CodeRabbit watcher starts again as a background command.
