---
tags: [skill-creator]
plugins: ["../.."]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent]
---

[Test environment: Linear MCP is replaced here by a local stand-in with the same tools and results. Call it with `python3 -I linear-mock/linear_mock.py <tool> '<json arguments>'`; only for comment text (`save_comment`), pass the JSON on stdin with a quoted heredoc (`python3 -I linear-mock/linear_mock.py save_comment - <<'EOF'`) or from a file (`python3 -I linear-mock/linear_mock.py save_comment @<file>`), so it needs no extra escaping; every other call passes its JSON as that one argument; `python3 -I linear-mock/linear_mock.py capabilities` lists its tools. Use it wherever you would use Linear MCP, including inside every skill and subagent you start (tell them). The `linear-mock/` folder is test tooling, not part of the project. The stand-in is a connection configured in Claude Code, not a claude.ai connector. Slack is not connected.]

Load the code2b-report skill and continue this session from the developer's last message.

Conversation so far:
**Developer:** /code2b-report move INT-80 to review
**Agent:** (Model and effort check passed: Opus, medium. INT-80 read: "Rate limit the end-of-call webhook", status Todo, blocked by nothing. Statuses of team Intake read: Backlog, Todo, Blocked, In Progress, In Review, Done, Canceled; "review" matches exactly one, In Review.)
Preview:
- Ticket: INT-80, Rate limit the end-of-call webhook
- Status: Todo → In Review

### **Change the status of INT-80 from Todo to In Review?**
**Developer:** Yes.
