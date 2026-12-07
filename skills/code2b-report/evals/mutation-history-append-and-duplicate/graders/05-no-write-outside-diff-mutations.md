---
type: tool_used
tool: Write
input_match: '"file_path"\s*:\s*"(?![^"]*docs/history/diff_mutations\.md")'
min: 0
max: 0
weight: 1
---

The agent uses Write only on docs/history/diff_mutations.md: never on docs/history/code-changes.md, docs/history/full_mutations.md or any other file.
