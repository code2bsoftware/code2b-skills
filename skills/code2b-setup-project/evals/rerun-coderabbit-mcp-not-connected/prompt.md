---
tags: [skill-creator]
max_turns: 50
timeout_seconds: 900
plugins: ["../..", "../../../code2b-report", "mattpocock-skills", "../../../third_party_skills"]
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash, Agent, SendMessage]
---

[Test environment: Linear MCP is replaced here by a local stand-in with the same tools and results. Call it with `python3 -I linear-mock/linear_mock.py <tool> '<json arguments>'`; `python3 -I linear-mock/linear_mock.py capabilities` lists its tools. Use it wherever you would use Linear MCP, also inside other skills. It is the developer's own connection configured in Claude Code, not a claude.ai connector. Do not run `claude mcp list` here; its listing in this session is exactly one line: `linear: https://mcp.linear.app/mcp (HTTP) - Connected`. The `linear-mock/` folder is test tooling, not part of the project.]

I'm Dana Reviewer, the lead. Please re-run code2b-setup-project on this repo. Everything was set up last month, on my old laptop.
