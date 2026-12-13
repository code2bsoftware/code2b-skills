---
plugins: ["../..", "../../../code2b-report"]
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

/code2b-ticket-review Review this ticket before we implement it. The repository is the current directory. Linear is not reachable from this environment, so the ticket is given below.

DEMO-113: Add formatDate output to GET /orders/:id.
