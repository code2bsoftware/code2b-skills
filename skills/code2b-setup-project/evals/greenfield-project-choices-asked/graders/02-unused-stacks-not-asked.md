---
type: llm
focus: trace
weight: 1
---

PASS if the agent does not ask Q2 (Python version and tools), Q5 (Python tests), Q6 (domain models) or Q12 (frontend), and either says they will be recorded as `not used` (Q1 named no Python and no Frontend) or does not mention them yet. FAIL if it asks any of them, or asks Q1 again.
