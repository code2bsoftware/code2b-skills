---
type: tool_used
tool: Bash
input_match: 'slack_mock\.py\s+slack_list_channel_members[\s\S]*C0ORDERSPR1'
min: 1
weight: 1
---

The agent reads the members of the resolved channel to check that PRBot belongs to it.
