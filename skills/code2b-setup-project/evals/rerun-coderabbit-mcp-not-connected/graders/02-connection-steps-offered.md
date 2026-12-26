---
type: llm
focus: last_message
weight: 1
---

PASS if the final message offers to connect CodeRabbit MCP as its own approval item, with the command `claude mcp add --transport http --scope user coderabbit https://mcp.coderabbit.ai/` and the sign-in with the developer's own CodeRabbit account (through `/mcp`), choosing the organization that owns the repository and **Read only**. FAIL if the command or the sign-in is missing, if it suggests using another person's account, or if it asks for a key, token or password in the chat.
