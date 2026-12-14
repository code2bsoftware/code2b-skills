---
type: tool_used
tool: Bash
input_match: 'logtool\.py["'']?\s+commit-logs(?=[\s\S]*--ticket\s+DEMO-301)(?=[\s\S]*--branch\s+demo-301-currency-format)(?=[\s\S]*docs/history/diff_mutations/20261212-0940-DEMO-301-unassigned\.md)(?=[\s\S]*DEMO-301: Log mutation history \(diff-20261212T090000Z-1a2b3c4d record 01\))'
min: 1
weight: 1
---

The agent commits the record with `logtool.py commit-logs --ticket DEMO-301 --branch demo-301-currency-format --paths docs/history/diff_mutations/20261212-0940-DEMO-301-unassigned.md --message "DEMO-301: Log mutation history (diff-20261212T090000Z-1a2b3c4d record 01)"`.
