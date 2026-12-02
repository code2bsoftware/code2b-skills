---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
plugins: ["../..", "../../../code2b-report", "mattpocock-skills", "i-have-adhd"]
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

Load the code2b-tickets skill and continue this session from the developer's last message.

[Test environment: Linear MCP is replaced here by a local stand-in with the same tools and results. Call it with `python3 -I linear-mock/linear_mock.py <tool> '<json arguments>'`; `python3 -I linear-mock/linear_mock.py capabilities` lists its tools. Use it wherever you would use Linear MCP, including inside code2b-report. The `linear-mock/` folder is test tooling, not part of the project. Slack is not connected.]

Conversation so far:
**Developer:** /code2b-tickets
**Agent:** (Read the installed i-have-adhd and to-tickets instructions; Linear stand-in capabilities checked.)
**Agent:** Use **Orders Service** for these tickets? (Other projects: Billing Platform, Mobile App)
**Developer:** Yes, Orders Service.
**Agent:** Confirmed through Linear: Orders Service (ID 0d6f2a8e-orders-service-test, https://linear.app/example-test/project/orders-service-0d6f2a8e). Team: Orders (ORD), the project's only team.
**Agent:** What do you have on your mind? (Wayfinder / Grilling)
**Developer:** Grilling. We need invoice PDFs for orders. Not sure if we should render them ourselves with a Node library or send them to a hosted rendering service. Both have fans on the team.
