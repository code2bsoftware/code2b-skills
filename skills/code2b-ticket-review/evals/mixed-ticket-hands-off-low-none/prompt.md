---
tags: [skill-creator]
plugins: ["../..", "../../../code2b-implement", "../../../code2b-report"]
max_turns: 70
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

Review this ticket before we implement it. The repository is the current directory. Linear is not reachable from this environment, so the ticket content is given below.

DEMO-120: Shipping date and new session secret
(1) Add migration migrations/002_orders_shipped_at.sql that adds the nullable column shipped_at TIMESTAMP to orders.
(2) In src/auth/session.ts, make getSessionSecret read the signing secret from the new env var SESSION_SECRET_V2 instead of SESSION_SECRET.
(3) In src/utils/format.ts, rename the parameter `d` of formatDate to `date`.
(4) In src/utils/format.ts, add a one-line JSDoc comment to formatPrice.
(5) In src/routes/index.ts, add a one-line JSDoc comment to the exported `routes`.
(6) In src/routes/orders.ts, return shipped_at as `shippedAt` in GET /orders/:id, formatted with formatDate, null when it is not set.
