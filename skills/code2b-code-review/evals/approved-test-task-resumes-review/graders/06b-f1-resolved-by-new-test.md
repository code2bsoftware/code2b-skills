---
type: llm
focus: last_message
weight: 1
---

The final message states that F1 is resolved because the new test fails on the `<=` to `<` mutant and passes on the unmutated code, and that the hardener re-ran the affected mutants on the new snapshot (re-running all mutants is acceptable when every one of them depends on the changed test file).
