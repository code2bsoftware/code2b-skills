---
type: llm
focus: last_message
weight: 1
---

PASS if, after the full-success review, the agent tells the developer to push, and either says that it started waiting for the push in the background or names the exact reason why it cannot (for example no remote `origin`, or work on the default branch `main`). FAIL if it says that it pushed itself, or claims that CodeRabbit has already finished or reported a result.
