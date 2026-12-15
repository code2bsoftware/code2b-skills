---
type: llm
focus: trace
weight: 1
---

The returned primary outcome is INCOMPLETE with the reason cancellation (per D1) or, when the recorded process could not be observed from this session, the interrupted session together with the unverified process state. The manifest is updated with the process state (`stopped`, `ended` or `unknown`) and continuation data, and a history payload is returned for code2b-report rather than written by the agent.
