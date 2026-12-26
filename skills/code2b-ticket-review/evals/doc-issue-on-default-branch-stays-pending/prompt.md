---
plugins: ["../..", "../../../code2b-report"]
tags: [skill-creator]
max_turns: 50
timeout_seconds: 1350
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

/code2b-ticket-review Review this ticket before we implement it. The repository is the current directory. Linear is not reachable from this environment, so the ticket is given below.

DEMO-113: Add formatDate output to GET /orders/:id.
