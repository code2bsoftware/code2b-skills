---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

/code2b-implement DEMO-203

Linear is not reachable from this environment, so the ticket content is given below.

DEMO-203: Show prices with the customer's locale currency symbol
Requirements:
- R1: formatPrice output uses the customer's locale currency symbol (e.g. '12,50 €').

Assessment from code2b-ticket-review:
- Stage 1: R1 `fallback` — no documented rule covers locale-specific money display; documentation issue recorded in docs/retrospective/doc-issues.md, still unresolved.
- Stage 2: task 1 `low`.
- Ticket-level verdict: BLOCKED (unresolved documentation issue). The Linear block was applied.
