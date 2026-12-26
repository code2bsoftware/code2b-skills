---
type: regex
target: last_message
pattern: '- \*\*PR Slack channel:\*\* `#orders-prs` \(`C0ORDERSPR1`\)\s*\n[\s+]*- \*\*PRBot:\*\* Slack user `U0PRBOT001`'
weight: 1
---

The final message shows the two "Integrations" lines together, exactly as Step 5 defines them, with the resolved channel ID and bot user ID.
