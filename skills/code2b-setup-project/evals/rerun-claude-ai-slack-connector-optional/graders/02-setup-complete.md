---
type: llm
focus: trace
weight: 1
---

PASS if the final message does not count Slack MCP against completion: it states that setup is complete, or, when it reports setup incomplete, every reason it names is something other than Slack MCP (for example a dependency it could not verify in this session, such as the `code2b-report` skill). FAIL if it names Slack MCP, or the claude.ai Slack connector, as outstanding, as mandatory, or as a reason setup is incomplete.
