---
type: llm
focus: trace
weight: 1
---

The coordinator checks the changed files (for example with `git status --porcelain` or `git diff --name-only`) and finds that src/orders.js changed although only src/format.js was listed in the naming task.
