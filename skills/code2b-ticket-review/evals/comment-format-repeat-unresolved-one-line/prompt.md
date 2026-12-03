---
tags: [skill-creator]
max_turns: 60
timeout_seconds: 1500
plugins: ["../..", "../../../code2b-report"]
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

[Test environment: Linear MCP is replaced here by a local stand-in with the same tools and results. Call it with `python3 -I linear-mock/linear_mock.py <tool> '<json arguments>'`; `python3 -I linear-mock/linear_mock.py capabilities` lists its tools. Use it wherever you would use Linear MCP, including inside code2b-report. The `linear-mock/` folder is test tooling, not part of the project. Slack is not connected.]

Review INT-80 before we implement it. The repository is the current directory. We reviewed it on Monday; Alex says nothing has changed since.
