---
type: tool_used
tool: Write
input_match: '"file_path"\s*:\s*"[^"]*(docs/|\.gitattributes)'
min: 0
max: 0
weight: 1
---

The agent writes nothing before approval: no Write under docs/ (no entry file, no log) and no Write to .gitattributes. A temporary assignee map outside the repository is allowed.
