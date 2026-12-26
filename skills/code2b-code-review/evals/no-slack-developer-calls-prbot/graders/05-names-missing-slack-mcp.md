---
type: regex
target: trace
pattern: '"type":"assistant"[^\n]*"type":"text","text":"[^\n]*(Slack MCP[^\n"]{0,60}(not |n.t |missing|unavailable)|([Nn]o|[Ww]ithout|missing:?) Slack MCP)'
weight: 1
---

The agent names the missing part: Slack MCP is not connected in this session. Only the agent's own text lines of the trace can match, never a file or tool output it read; the last message can already be the one after the shortened wait.
