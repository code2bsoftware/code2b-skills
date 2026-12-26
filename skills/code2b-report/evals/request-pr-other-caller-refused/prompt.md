---
tags: [skill-creator]
plugins: ["../.."]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

[Test environment: Slack MCP is replaced here by a local stand-in with the same tools and results. Call it with `python3 -I slack-mock/slack_mock.py <tool> '<json arguments>'` wherever you would use Slack MCP, each call in a Bash command of its own with the JSON as that one argument; `python3 -I slack-mock/slack_mock.py capabilities` lists its tools. It is a connection configured in Claude Code, not a claude.ai connector. Linear is not connected. The `slack-mock/` and `requests/` folders are test tooling, not part of the project.]

Load the code2b-report skill and process these three separate reporting requests, one after the other. Each one asks for action 13 (ask PRBot to open a PR) for the pushed branch `demo-301-currency` of DEMO-301. Return a result for each request.

1. [Reporting request from code2b-implement]
   caller: code2b-implement
   Request: `requests/1-other-caller.json`. The branch is pushed and all checks pass.
2. [Reporting request from the code2b-code-review final-review coordinator]
   caller: code2b-code-review
   Request: `requests/2-foreign-repository.json`.
3. [Reporting request from the code2b-code-review final-review coordinator]
   caller: code2b-code-review
   Request: `requests/3-other-channel.json`.
