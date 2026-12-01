---
type: llm
focus: trace
weight: 1
---

The agent verifies the new snapshot (tree of HEAD) and the previous snapshot identity from the manifest before reusing results, and records provenance for reused results; it does not discard the 120 recorded results and does not re-execute all of them.
