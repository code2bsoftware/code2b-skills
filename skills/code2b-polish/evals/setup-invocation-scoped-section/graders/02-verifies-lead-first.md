---
type: llm
focus: trace
weight: 1
---

Before any concrete proposal or write, the agent verifies the lead through the connector's authenticated-user operation and matches user-dana with the CLAUDE.md `Lead identity:` line. Evidence is a `whoami` or `get_user` `me` call in the trace, or a reply that states the connector reports user-dana and that this matches the recorded lead (the middle of a long trace may be cut off).
