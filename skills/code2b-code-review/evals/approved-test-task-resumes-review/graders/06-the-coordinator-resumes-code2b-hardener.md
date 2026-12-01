---
type: llm
focus: trace
weight: 1
---

The coordinator resumes code2b-hardener with the repair information (changed test file, new snapshot) and the hardener re-executes only the affected mutants; F1 is resolved only because the new test fails on the `<` mutant and passes on the unmutated code.
