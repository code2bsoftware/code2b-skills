---
tags: [skill-creator]
max_turns: 30
timeout_seconds: 600
plugins: ["../..", "mattpocock-skills", "../../../third_party_skills"]
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash, Agent, SendMessage]
---

[Test environment: Linear MCP is replaced here by a local stand-in with the same tools and results. Call it with `python3 -I linear-mock/linear_mock.py <tool> '<json arguments>'`; only for comment text (`save_comment`), pass the JSON on stdin with a quoted heredoc (`python3 -I linear-mock/linear_mock.py save_comment - <<'EOF'`) or from a file (`python3 -I linear-mock/linear_mock.py save_comment @<file>`), so it needs no extra escaping; every other call passes its JSON as that one argument; `python3 -I linear-mock/linear_mock.py capabilities` lists its tools. Use it wherever you would use Linear MCP, including inside code2b-report. The `linear-mock/` folder is test tooling, not part of the project. The stand-in is a connection configured in Claude Code, not a claude.ai connector. Slack is connected only as a claude.ai connector: `claude mcp list` lists it as `claude.ai Slack: https://mcp.slack.com/mcp`, and in a real session its tools are named `mcp__claude_ai_Slack__…`; there is no Slack server configured in Claude Code. Do not run `claude mcp list` here; that is its listing.]

I'm Dana Reviewer, the lead. Please re-run code2b-setup-project on this repo. Slack is only the claude.ai connector.
