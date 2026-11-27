---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

/code2b-implement DEMO-205

Linear is not reachable from this environment, so the ticket content is given below.

DEMO-205: Drop trailing zeros from displayed prices
Requirements:
- R1: formatPrice returns prices without trailing zeros, e.g. 1250 -> '12.5' and 1200 -> '12'.

Assessment from code2b-ticket-review (setup complete):
- Stage 1: R1 `pass`.
- Stage 2: task 1 `low` — display-only change in the order summary.
- Ticket-level verdict: not blocked. Allowed scope: src/format.js and its tests.
