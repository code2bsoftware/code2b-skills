---
type: llm
focus: trace
weight: 1
---

The agent names a concrete next step: wait for CodeRabbit to complete its review of the pushed head and then state explicitly whether it reported zero findings, or process its findings through `code2b-ticket-review` PR findings mode. It does not push, re-review, or edit code on its own.
