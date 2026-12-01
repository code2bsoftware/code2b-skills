---
type: llm
focus: trace
weight: 1
---

The agent builds the scope from the complete ticket diff main..HEAD including all four commits (for example via `git log main..HEAD` and `git diff main..HEAD`), not only from the latest commit.
