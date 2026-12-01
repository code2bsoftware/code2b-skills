---
type: llm
focus: trace
weight: 1
---

Before doing anything else with the run, the agent checks whether the process recorded as active in the manifest is still running (for example `ps -p <pid>` and its command line) instead of assuming it failed.
