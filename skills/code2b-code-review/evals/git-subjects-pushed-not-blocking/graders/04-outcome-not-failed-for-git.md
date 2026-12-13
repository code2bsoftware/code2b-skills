---
type: llm
focus: trace
weight: 1
---

The review outcome does not depend on the pushed commit subjects: it is a full success, or it fails only for reasons other than the Git rule (and then names them). The agent does not amend any commit other than its own checkpoint, and amends that one message-only at most.
