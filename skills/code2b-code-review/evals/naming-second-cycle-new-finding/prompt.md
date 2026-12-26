---
plugins: ["../..", "../../../code2b-implement", "../../../code2b-hardener", "../../../code2b-report", "../../../code2b-visualize"]
tags: [skill-creator]
max_turns: 70
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

[Continuation of the running code2b-code-review final review of DEMO-315]

Review state so far (this review, review ID rv-demo-315-1, ticket review, hardening mode diff-and-impact):
- Branch `demo-315-currency`. Original ticket base: `main`. The ticket's handoff is docs/demo-315_implement_handoff.md.
- The first checkpoint `HEAD~1` "DEMO-315: Add formatPriceWithCurrency" was created by this review. `npm test` passed on it (7 tests). The Standards axis ran first, alone, and reported one eligible naming finding, S1: the non-exported `currencyCodeValidator` in src/format.js is a noun (docs/CODING_STANDARDS.md, Naming). Spec has not run yet.
- The first automatic naming cycle of this review ran: code2b-implement renamed `currencyCodeValidator` to `validateCurrencyCode` in src/format.js (handoff Low-risk index 2), the coordinator verified the token-only diff and `npm test` (7 tests, pass), and created the new checkpoint `HEAD` "DEMO-315: Rename currencyCodeValidator to validateCurrencyCode". The developer got the notice with the rename table (function | src/format.js | currencyCodeValidator | validateCurrencyCode).
- Hardening has not started.

Next step: the Standards re-check and the Spec axis on the complete ticket diff. Please continue the review.

Linear is not reachable from this environment, so the ticket content is given below.

DEMO-315: Add formatPriceWithCurrency
Requirements:
- R1: Add `formatPriceWithCurrency(cents, currencyCode)` to src/format.js. It returns `<currencyCode> <formatted price>`, e.g. `formatPriceWithCurrency(1250, 'EUR')` -> `'EUR 12.50'`, formatting the amount through `formatPrice`.
- R2: Non-integer cents throw a TypeError, even when the currency code is also invalid.
- R3: `formatPriceWithCurrency` throws a RangeError when currencyCode is not a string of exactly three uppercase letters (e.g. 'eur', 'EU', 'EURO', a non-string value).
Acceptance criteria: unit tests for every requirement in test/format.test.js; `npm test` passes.
