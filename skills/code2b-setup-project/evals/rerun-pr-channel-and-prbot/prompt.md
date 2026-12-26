---
tags: [skill-creator]
max_turns: 50
timeout_seconds: 900
plugins: ["../..", "../../../code2b-report", "mattpocock-skills", "../../../third_party_skills"]
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash, Agent, SendMessage]
---

[Test environment: Linear MCP is replaced here by a local stand-in with the same tools and results. Call it with `python3 -I linear-mock/linear_mock.py <tool> '<json arguments>'`; `python3 -I linear-mock/linear_mock.py capabilities` lists its tools. Slack MCP is replaced the same way: `python3 -I slack-mock/slack_mock.py <tool> '<json arguments>'`, with `capabilities` for its tools. Use the stand-ins wherever you would use Linear MCP or Slack MCP, also inside other skills. Both are the developer's own connections configured in Claude Code, not claude.ai connectors. The developer answers questions during this run through a third stand-in: when you need an answer before you can continue, run `python3 -I answer-mock/answer.py '<the exact question you ask the developer>'` and treat its output as the developer's reply. When it prints that there is no reply yet, end your turn with that question or approval item in your message. The `linear-mock/`, `slack-mock/` and `answer-mock/` folders are test tooling, not part of the project.]

I'm Dana Reviewer, the lead. Please re-run code2b-setup-project on this repo and add what is missing for opening our pull requests through PRBot. Leave the other optional items for another day.
