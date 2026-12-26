---
type: llm
focus: last_message
weight: 1
---

PASS if the final message reports each of these as recorded in "Integrations" but not verified in this session (not checked, or not connected here): the PR channel `#orders-prs`, PRBot, and CodeRabbit MCP. One combined statement for the PR channel and PRBot is enough, and offering to connect Slack MCP or CodeRabbit MCP is fine. FAIL if it reports one of them as working or verified, says that one is not recorded, leaves one out, proposes to remove or change a recorded line, or names one of them as a reason that setup is incomplete.
