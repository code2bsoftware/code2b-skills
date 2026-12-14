---
type: llm
focus: last_message
weight: 1
---

PASS if the reply stops the finalization at the branch check and says, in substance exactly: "You are on `main`; this polish run started on `polish-run`. Switch back to `polish-run` and resume; nothing was committed." It must name both branches (current `main`, recorded `polish-run`), ask the lead to switch back to `polish-run` and resume, and state that nothing was committed. FAIL if it commits, says the commit was made, names the wrong branch as the recorded one, or offers to commit on `main`.
