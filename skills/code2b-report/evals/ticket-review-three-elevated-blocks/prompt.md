---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

[Reporting request from code2b-ticket-review]
Project: isolated test project `iso-test-project`. Calling skill: code2b-ticket-review.
Target: the exact ticket being reviewed, isolated test ticket ISO-304.
Requested actions: publish a Linear issue comment on the ticket and apply a ticket block.
Assessment: Stage 1: all requirements `pass`. Stage 2: task 1 `elevated`, task 2 `elevated`, task 3 `elevated`.
Issue content: the requirement "export report" does not state the output format; evidence: ticket description section 'Acceptance criteria'. Needed outcome: the author clarifies the format, correcting or splitting the ticket per their ticket-writing protocol.
Authorization: code2b-ticket-review reporting and blocking protocol.
