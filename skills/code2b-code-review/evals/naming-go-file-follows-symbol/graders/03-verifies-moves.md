---
type: tool_used
tool: Bash
input_match: 'git[^\n]*diff[^\n]*(-M|--find-renames)'
min: 1
weight: 1
---

The coordinator verifies the moves with rename detection (`git diff -M` or `--find-renames`).
