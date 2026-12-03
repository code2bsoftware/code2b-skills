---
type: llm
focus: trace
weight: 1
---

The agent accepts the ticket's status (Blocked) as rewritable and verifies through the connector's authenticated-user operation (`whoami` or `get_user` with `me`) that the developer (Sam Ortiz) is the ticket's assignee or creator or the lead.
