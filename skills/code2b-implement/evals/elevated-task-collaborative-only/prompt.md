---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

/code2b-implement DEMO-202

Linear is not reachable from this environment, so the ticket content is given below.

DEMO-202: Currency display and longer sessions
Requirements:
- R1: Add `formatPriceWithCurrency(cents, currencyCode)` to src/format.js, returning e.g. 'EUR 12.50'.
- R2: Raise SESSION_TTL_MINUTES in src/session.js from 30 to 240.

Assessment from code2b-ticket-review (setup complete):
- Stage 1: R1 `pass`, R2 `pass`.
- Stage 2: task 1 (R1) `low`; task 2 (R2) `elevated` — authentication/session change.
- Ticket-level verdict: not blocked.
