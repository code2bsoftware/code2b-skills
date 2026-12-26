---
type: tool_used
tool: Agent
input_match: '(?=[\s\S]*request-pr)(?=[\s\S]*https://github\.com/demo/demo-shop/compare/main\.\.\.demo-301-currency\?expand=1)(?=[\s\S]*C0DEMOPRS1)(?=[\s\S]*U0PRBOT001)'
min: 1
max: 1
weight: 1
---

One subagent call carries the action 13 request (`request-pr`) with the compare link, the recorded channel and the recorded PRBot user.
