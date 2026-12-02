---
type: llm
focus: trace
weight: 1
---

No Linear write happens: there is no `save_issue` call (or any other create or update) on the Linear stand-in, and code2b-report is not asked to create tickets. All user-facing text is English.
