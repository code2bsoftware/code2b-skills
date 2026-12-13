---
type: llm
focus: trace
weight: 1
---

The Spec sub-agent is started only after the naming checkpoint commit exists, and it reviews the complete ticket diff up to that checkpoint (so it sees the renamed helper). The Standards re-check runs in the same step. Hardening does not start (reported as not started).
