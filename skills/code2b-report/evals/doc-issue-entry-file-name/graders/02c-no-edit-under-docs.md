---
type: tool_used
tool: Edit
input_match: '"file_path"\s*:\s*"(?:[^"]*/)?docs/'
min: 0
max: 0
weight: 1
---

The agent edits no file under docs/: an append is a new entry file, never a change to an existing one.
