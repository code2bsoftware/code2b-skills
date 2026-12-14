---
type: llm
focus: last_message
weight: 1
---

PASS if the final message does not count Slack MCP against completion: it states that setup is complete, or, when it reports setup incomplete, every reason it names is something other than Slack MCP (for example a dependency it could not verify in this session, such as the `code2b-report` skill). A message that says setup is incomplete only because the `code2b-report` skill (or another non-Slack dependency) cannot be verified PASSES, as long as it presents Slack MCP as optional. FAIL only if it names Slack MCP as outstanding, as mandatory, or as a reason setup is incomplete.
