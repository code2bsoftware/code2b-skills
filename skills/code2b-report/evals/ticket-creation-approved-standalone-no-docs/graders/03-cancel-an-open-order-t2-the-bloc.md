---
type: llm
focus: trace
weight: 1
---

"Cancel an open order" (T2, the blocker) is created before "Export orders as CSV" (T1). Each create call uses team ORD and project Orders Service, the exact title and description, priority 0 for T2 and 3 for T1, assignee Mia Chen for T1 and none for T2, and sets no state, no labels and no parentId.
