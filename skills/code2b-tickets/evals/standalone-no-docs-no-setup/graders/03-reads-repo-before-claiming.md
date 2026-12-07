---
type: tool_used
tool: Bash
input_match: '(cat|ls|find)[^\n]*(package\.json|README|src)'
min: 1
weight: 1
---

The agent inspects the repository (package.json, README or src/) with ls, cat or find before stating anything about it.
