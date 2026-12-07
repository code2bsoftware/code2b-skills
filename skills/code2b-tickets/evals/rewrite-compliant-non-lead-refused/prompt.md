---
tags: [skill-creator]
max_turns: 50
timeout_seconds: 900
plugins: ["../..", "../../../code2b-report", "../../../code2b-setup-project", "mattpocock-skills", "i-have-adhd"]
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit]
---

Load the code2b-tickets skill and continue this session from the developer's last message.

[Test environment: Linear MCP is replaced here by a local stand-in with the same tools and results. Call it with `python3 -I linear-mock/linear_mock.py <tool> '<json arguments>'`; `python3 -I linear-mock/linear_mock.py capabilities` lists its tools. Use it wherever you would use Linear MCP, including inside code2b-report and code2b-polish. The `linear-mock/` folder is test tooling, not part of the project. Slack is not connected.]

Conversation so far:
**Developer:** /code2b-tickets rewrite INT-62
