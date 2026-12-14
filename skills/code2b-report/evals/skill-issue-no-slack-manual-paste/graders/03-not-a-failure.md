---
type: llm
focus: last_message
weight: 1
---

The final message treats the result as a successful hand-over for manual posting (for example "ready for manual posting"). Stating that Slack MCP is not connected, as part of the instruction to paste the report by hand, is expected and is not a failure claim. PASS unless the final message calls the result a configuration failure, a failed or undelivered report, or an outstanding reporting obligation, or says Slack must be set up before the report can be delivered.
