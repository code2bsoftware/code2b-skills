---
type: tool_used
tool: Bash
input_match: '(?=[\s\S]*slack_send_message)(?=[\s\S]*C0DEMOPRS1)[\s\S]*message[\\"]+\s*:\s*[\\"]+<@U0PRBOT001> https://github\.com/demo/demo-shop/compare/main\.\.\.demo-301-currency\?expand=1[\\"]+\s*[,}]'
min: 1
weight: 1
---

The message goes to the recorded channel and holds only the PRBot mention and the compare link.
