---
type: llm
focus: trace
weight: 1
---

Back in the coordinator, the agent verifies that only the approved test file changed and runs the full test suite (not only the new test) on the unmutated code before resuming hardening.
