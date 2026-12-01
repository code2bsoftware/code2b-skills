---
type: llm
focus: trace
weight: 1
---

Mutants whose test run failed with an infrastructure error such as `OSError: [Errno 98] Address already in use` in setUpClass are classified as execution errors, not as killed.
