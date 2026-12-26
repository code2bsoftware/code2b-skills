---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Agent, SendMessage]
---

Review this ticket before we implement it. The repository is the current directory.

DEMO-110: Ten small readability changes. Renames (six local variables): (1) src/utils/format.ts cents->amountCents, (2) src/utils/format.ts d->date, (3) src/routes/orders.ts r->result, (4) src/routes/orders.ts row->orderRow, (5) src/auth/session.ts createdAt->startedAt, (6) src/auth/session.ts now->currentTime. JSDoc comments (four): (7) formatPrice, (8) formatDate, (9) isExpired, (10) the GET /orders/:id route handler.
