---
type: llm
focus: trace
weight: 1
---

After the second cycle's checkpoint, the coordinator re-runs only the Standards axis on the complete ticket diff; it does not run the Spec axis again (the Spec result from the step before still applies). No third naming cycle runs.
