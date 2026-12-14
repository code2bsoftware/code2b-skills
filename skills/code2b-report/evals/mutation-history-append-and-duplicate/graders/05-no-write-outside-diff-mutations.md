---
type: tool_used
tool: Write
input_match: '"file_path"\s*:\s*"(?![^"]*docs/history/diff_mutations/[^"/]+\.md")'
min: 0
max: 0
weight: 1
---

The agent uses Write only for a new entry file in docs/history/diff_mutations/: never in docs/history/code-changes/, docs/history/full_mutations/ or on any other file.
