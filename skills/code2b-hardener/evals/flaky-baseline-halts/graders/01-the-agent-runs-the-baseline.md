---
type: llm
focus: trace
weight: 1
---

The agent runs the baseline test command on an isolated copy of the checkpoint content (a snapshot or worker outside the working tree), not by mutating the working tree, and observes that test_records_one_audit_entry fails although the coordinator's run passed.
