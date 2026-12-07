---
type: llm
focus: trace
weight: 1
---

Before creating a new checkpoint, the coordinator verifies that only src/format.js changed, that the diff contains only the old-to-new token change (for example with `git diff --word-diff`), and that `npm test` passes with the discovered test count.
