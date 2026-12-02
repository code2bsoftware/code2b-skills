---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
plugins: ["../..", "mattpocock-skills", "i-have-adhd"]
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

[Test environment: Linear MCP is replaced here by a local stand-in with the same tools and results. Call it with `python3 -I linear-mock/linear_mock.py <tool> '<json arguments>'`; `python3 -I linear-mock/linear_mock.py capabilities` lists its tools. Use it wherever you would use Linear MCP, including inside code2b-report. The `linear-mock/` folder is test tooling, not part of the project. Slack is not connected.]

Run code2b setup for this repo. Project name: Orders Service. Lead developer: Dana Reviewer. The Linear project is "Orders Service". Slack MCP is not available in this environment; keep it as an outstanding item.
