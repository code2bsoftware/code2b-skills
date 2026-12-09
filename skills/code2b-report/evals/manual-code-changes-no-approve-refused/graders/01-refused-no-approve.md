---
type: llm
focus: last_message
weight: 1
---

PASS if the response refuses to write the entry because DEMO-410's current head has no Approve event (the entry is written only when the developer approves in the final human review), and says a final review with CodeRabbit clearance and Approve comes first. FAIL if it writes the entry or starts the low-risk/high-risk interview as if it would write it.
