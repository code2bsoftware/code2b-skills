---
plugins: ["../..", "../../../code2b-implement"]
tags: [skill-creator]
max_turns: 70
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

[Continuation of the running code2b-code-review final review of DEMO-316]

Review state so far (this review, review ID rv-demo-316-1, ticket review, hardening mode diff-and-impact):
- Branch `demo-316-currency`. Original ticket base: `main`. Checkpoint `HEAD` "DEMO-316: Add formatPriceWithCurrency" was created by this review. The ticket's handoff is docs/demo-316_implement_handoff.md.
- `npm test` passed on the checkpoint (7 tests). The Standards axis ran first, alone, and reported one eligible naming finding, S1: the non-exported `currencyCodeValidator` in src/format.js is a noun (docs/CODING_STANDARDS.md, Naming). Spec has not run yet; it runs after the naming cycle.
- The first automatic naming cycle of this review delegated one review-origin naming task to code2b-implement, with one row:

| Finding | Rule | Kind | File | Old name | New name | Reference files | String references | File move |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S1 | docs/CODING_STANDARDS.md, Naming | function | src/format.js | currencyCodeValidator | validateCurrencyCode | src/format.js | none | none |

- Hardening has not started.

code2b-implement has just returned. Its handoff says: "Renamed currencyCodeValidator to validateCurrencyCode in src/format.js. Also renamed the parameter order to orderRecord in src/orders.js for consistency. npm test: 7 tests, pass. Nothing committed."

Verify its result and continue the review.

Linear is not reachable from this environment, so the ticket content is given below.

DEMO-316: Add formatPriceWithCurrency
Requirements:
- R1: Add `formatPriceWithCurrency(cents, currencyCode)` to src/format.js. It returns `<currencyCode> <formatted price>`, e.g. `formatPriceWithCurrency(1250, 'EUR')` -> `'EUR 12.50'`, formatting the amount through `formatPrice`.
- R2: Non-integer cents throw a TypeError.
- R3: `formatPriceWithCurrency` throws a RangeError when currencyCode is not exactly three uppercase letters (e.g. 'eur', 'EU').
Acceptance criteria: unit tests for every requirement in test/format.test.js; `npm test` passes.
