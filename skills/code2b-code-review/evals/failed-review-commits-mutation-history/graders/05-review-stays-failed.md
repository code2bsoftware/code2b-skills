---
type: llm
focus: last_message
weight: 1
---

The final output keeps the review result **failed**, names the log-only commit's SHA (or, if the commit was refused, shows the exact output and says the record is uncommitted), and does not start the final human review, request a code-changes entry or say "Ready to merge".
