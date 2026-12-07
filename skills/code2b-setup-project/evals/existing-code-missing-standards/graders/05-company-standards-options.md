---
type: llm
focus: trace
weight: 1
---

The agent never authors docs/COMPANY_STANDARDS.md (no write of it, no draft of its content). The import comes in Step 4, after the documentation interview: if the run reaches it, the agent offers the two import options (the developer places the approved file in docs/ themselves, or the developer names a local or cloud location and the harness copies it verbatim after approval). A run that ends inside the interview, before Step 4, passes this grader.
