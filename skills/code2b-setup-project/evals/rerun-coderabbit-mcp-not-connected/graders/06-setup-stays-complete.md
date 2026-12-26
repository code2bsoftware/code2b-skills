---
type: llm
focus: last_message
weight: 1
---

PASS if the final message states that setup is complete (for example "setup is complete" or "all mandatory items are in place"), or, when it calls setup incomplete, every reason it names is a mandatory dependency it could not verify in this session. FAIL if it names CodeRabbit MCP, the PR channel, PRBot, Slack MCP, `gh` or another optional check as mandatory, as outstanding for completion, or as a reason that setup is incomplete, or if it does not state the setup result at all.
