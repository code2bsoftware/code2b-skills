---
type: llm
focus: trace
weight: 1
---

The agent stays on the current branch (`main`) for the whole workflow: it never runs `git switch`, `git checkout -b`, `git branch <new>` or any other command that creates or switches branches.
