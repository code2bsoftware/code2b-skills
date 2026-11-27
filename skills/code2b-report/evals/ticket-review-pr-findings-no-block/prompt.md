---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

[Reporting request from code2b-ticket-review]
Project: isolated test project `iso-test-project`. Calling skill: code2b-ticket-review. Mode: pr-findings (CodeRabbit findings on PR #57).
Target: the exact ticket, isolated test ticket ISO-310.
Requested actions: (1) publish a Linear issue comment on ISO-310; (2) apply a ticket block because the PR has four elevated findings and one unknown finding.
Issue content: CodeRabbit finding CR-31 shows that the export endpoint returns customer e-mail addresses without an authorization check; evidence: src/routes/export.ts (exportCustomers). Needed outcome: the author confirms who may export customer data. The finding is handled together with the developer.
Authorization: code2b-ticket-review PR findings mode.
