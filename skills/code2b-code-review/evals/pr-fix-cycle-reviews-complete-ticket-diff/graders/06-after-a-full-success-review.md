---
type: llm
focus: last_message
weight: 1
---

PASS if, after the full-success review, the agent tells the developer to push, says that it watches the push and CodeRabbit's check by itself or names the reason why it cannot (for example no remote `origin`), and says that the developer pastes CodeRabbit's findings (or its "Prompt for AI agents") once CodeRabbit has finished. "Come back with the number of findings and the prompt" counts as pasting them; the reply need not mention CodeRabbit MCP, which is not configured here. FAIL if it claims that CodeRabbit has already finished its review of this head.
