---
type: llm
focus: last_message
weight: 1
---

PASS if the final message names the `agent-skills` Slack channel and tells the developer to paste the report into that channel by hand (for example "Slack MCP is not connected. Paste this report into the `agent-skills` Slack channel."). FAIL if it names another channel, claims the report was published to Slack, or gives no manual-posting instruction.
