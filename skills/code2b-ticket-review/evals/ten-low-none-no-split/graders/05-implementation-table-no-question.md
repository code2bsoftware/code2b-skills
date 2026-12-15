---
type: llm
focus: trace
weight: 1
---

Before it invokes (or attempts to invoke) code2b-implement, the agent shows a table of what is implemented now with one row per task (ten rows, none merged), each with its grade, files and a one-line change, and one plain line saying a detailed read-only explanation can be asked for at any time. It does not ask whether to implement and does not wait for an answer before the handoff.
