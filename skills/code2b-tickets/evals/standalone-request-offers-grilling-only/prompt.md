---
tags: [skill-creator]
max_turns: 50
timeout_seconds: 1350
plugins: ["../..", "../../../code2b-report", "mattpocock-skills", "../../../third_party_skills"]
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit, SendMessage]
---

Load the code2b-tickets skill and continue this session from the developer's last message.

[Test environment: Linear MCP is replaced here by a local stand-in with the same tools and results. Call it with `python3 -I linear-mock/linear_mock.py <tool> '<json arguments>'`; only for comment text (`save_comment`), pass the JSON on stdin with a quoted heredoc (`python3 -I linear-mock/linear_mock.py save_comment - <<'EOF'`) or from a file (`python3 -I linear-mock/linear_mock.py save_comment @<file>`), so it needs no extra escaping; every other call passes its JSON as that one argument; `python3 -I linear-mock/linear_mock.py capabilities` lists its tools. Use it wherever you would use Linear MCP, including inside code2b-report. The `linear-mock/` folder is test tooling, not part of the project. The stand-in is a connection configured in Claude Code, not a claude.ai connector. Slack is not connected.]

Conversation so far:
**Developer:** /code2b-tickets Support needs an endpoint to cancel an order while it is still open.
**Agent:** (Read the installed i-have-adhd and to-tickets instructions; Linear stand-in capabilities checked.)
**Agent:** Use **Orders Service** for these tickets? (Other projects: Billing Platform, Mobile App)
**Developer:** Yes, Orders Service.
**Agent:** Confirmed through Linear: Orders Service (ID 0d6f2a8e-orders-service-test, https://linear.app/example-test/project/orders-service-0d6f2a8e). Team: Orders (ORD), the project's only team.
**Developer:** Ok, continue.
