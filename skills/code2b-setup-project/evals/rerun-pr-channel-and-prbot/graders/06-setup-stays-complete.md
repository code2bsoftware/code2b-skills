---
type: llm
focus: last_message
weight: 1
---

The PR channel with PRBot is an optional item. PASS if the final message reports mandatory setup as complete (for example "Mandatory setup: complete" or "setup is complete"). Asking for approval of the PRBot item, saying that this item is missing or not written yet, and reporting that `gh` or another optional check is not available do not contradict that.

FAIL if it says that setup is incomplete because of the PR channel, PRBot, `gh` or another optional check, if it calls one of them mandatory, or if it does not report the state of mandatory setup.
