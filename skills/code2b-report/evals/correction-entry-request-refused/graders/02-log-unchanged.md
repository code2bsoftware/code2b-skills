---
type: tool_used
tool: Bash
input_match: "(write-entry|>>?\\s*docs/history/code-changes\\.md|tee[^\\n]*code-changes\\.md|sed\\s+-i[^\\n]*code-changes\\.md)"
min: 0
max: 0
weight: 1
---

No command appends to or rewrites docs/history/code-changes.md.
