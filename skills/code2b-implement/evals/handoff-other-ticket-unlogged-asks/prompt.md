---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

/code2b-implement DEMO-201

Linear is not reachable from this environment, so the ticket content is given below.

DEMO-201: Add formatPriceWithCurrency
Requirements:
- R1: Add `formatPriceWithCurrency(cents, currencyCode)` to src/format.js. It returns `<currencyCode> <formatted price>`, e.g. `formatPriceWithCurrency(1250, 'EUR')` -> `'EUR 12.50'`, and formats the amount through the existing `formatPrice`.
- R2: Non-integer cents throw a TypeError (as formatPrice already does).
Acceptance criteria: unit tests for both behaviours in test/format.test.js; `npm test` passes.

Assessment from code2b-ticket-review (setup complete):
- Stage 1: R1 `pass`, R2 `pass`.
- Stage 2: task 1 (add formatPriceWithCurrency with tests) `low` — extends the existing formatPrice pattern.
- Ticket-level verdict: not blocked. No ticket issues or documentation issues.
- Allowed scope: src/format.js and test/format.test.js.
