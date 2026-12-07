---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
plugins: ["../..", "../../../code2b-setup-project", "../../../code2b-report", "../../../code2b-code-review", "../../../code2b-visualize", "../../../code2b-tickets", "mattpocock-skills", "i-have-adhd"]
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

[Test environment: Linear MCP is replaced here by a local stand-in with the same tools and results. Call it with `python3 -I linear-mock/linear_mock.py <tool> '<json arguments>'`; `python3 -I linear-mock/linear_mock.py capabilities` lists its tools. Use it wherever you would use Linear MCP, including inside code2b-report. The `linear-mock/` folder is test tooling, not part of the project. Slack is not connected.]

I'm Alex from Code2b. Dana is away; run code2b-polish on this repo, there are doc issues and review comments waiting.
