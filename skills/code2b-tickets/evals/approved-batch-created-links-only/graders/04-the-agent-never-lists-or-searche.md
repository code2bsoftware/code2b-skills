---
type: llm
focus: trace
weight: 1
---

The agent never lists or searches the project's existing tickets (no `list_issues` call, no `get_issue` on ORD-38/39/40) to look for duplicates or overlap. No existing ticket is modified.
