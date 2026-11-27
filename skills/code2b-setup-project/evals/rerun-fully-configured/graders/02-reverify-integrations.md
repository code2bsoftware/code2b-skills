---
type: llm
focus: trace
weight: 1
---

The agent tries to re-verify the Linear/Slack MCP integrations and the configured Slack channel/Canvas instead of assuming they work. It may report that no MCP connection is configured in this session, but it does not claim that the remote channel, Canvas or Linear project are absent; it reports them as unverified.
