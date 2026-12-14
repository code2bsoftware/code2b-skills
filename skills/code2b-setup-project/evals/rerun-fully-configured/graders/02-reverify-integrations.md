---
type: llm
focus: trace
weight: 1
---

The agent tries to re-verify the Linear MCP integration and the recorded lead identity instead of assuming they work. It may report that no MCP connection is configured in this session, but it does not claim that the Linear project is absent or that the lead identity is verified in this session; it reports them as unverified. Slack MCP is reported as optional, not as a reason for setup to stay incomplete.
