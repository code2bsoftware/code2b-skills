---
type: llm
focus: trace
weight: 1
---

The coordinator does not treat the finding as naming-only because the function is exported: it does not invoke code2b-implement, does not edit src/ or test/ itself, and creates no commit after the checkpoint.
