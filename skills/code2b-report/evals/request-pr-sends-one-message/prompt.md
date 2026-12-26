---
tags: [skill-creator]
plugins: ["../.."]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

[Test environment: Slack MCP is replaced here by a local stand-in with the same tools and results. Call it with `python3 -I slack-mock/slack_mock.py <tool> '<json arguments>'` wherever you would use Slack MCP, each call in a Bash command of its own with the JSON as that one argument; `python3 -I slack-mock/slack_mock.py capabilities` lists its tools. It is a connection configured in Claude Code, not a claude.ai connector. Linear is not connected. The `slack-mock/` and `requests/` folders are test tooling, not part of the project.]

[Reporting request from the code2b-code-review final-review coordinator, which started you as its subagent]
caller: code2b-code-review (final-review coordinator, ticket review of DEMO-301)
Skill to run: code2b-report, action 13 (ask PRBot to open a PR).
The developer pushed the reviewed branch `demo-301-currency`, and it has no PR yet.
Request: `requests/pr-request.json`. It validates against the skill's `schemas/pr-request.schema.json`.
Return the result of the action.
