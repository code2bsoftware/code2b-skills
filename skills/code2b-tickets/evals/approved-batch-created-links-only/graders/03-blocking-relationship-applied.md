---
type: tool_used
tool: Bash
input_match: '^(?=[\s\S]*save_issue)(?=[\s\S]*ORD-43)(?=[\s\S]*blockedBy)(?=[\s\S]*ORD-42)'
min: 1
max: 1
weight: 1
---

The blocking relationship is a separate write after both tickets exist: it names their confirmed identifiers.
