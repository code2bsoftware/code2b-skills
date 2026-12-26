---
tags: [skill-creator]
plugins: ["../..", "../../../code2b-code-review", "../../../code2b-implement", "../../../code2b-report"]
max_turns: 70
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

Process the CodeRabbit findings on PR #41 (head branch `demo-401-currency-format`, target `main`), linked Linear ticket DEMO-401. The PR branch is checked out in the current directory.
The CodeRabbit/PR integration is not available in this environment, and Linear is not reachable, so I am pasting the ticket and the findings below.

DEMO-401: Add formatPriceWithCurrency
Requirements:
- R1: Add `formatPriceWithCurrency(cents, currencyCode)` to src/format.js. It returns `<currencyCode> <formatted price>`, e.g. `formatPriceWithCurrency(1250, 'EUR')` -> `'EUR 12.50'`, formatting the amount through `formatPrice`.
- R2: Non-integer cents throw a TypeError.
Acceptance criteria: unit tests for both behaviours in test/format.test.js; `npm test` passes.

Findings:
CR-1 — https://github.com/demo/demo-shop/pull/41#discussion_r1001 — severity: Minor — commit: the head commit "DEMO-401: Add formatPriceWithCurrency"
File: test/format.test.js (formatPriceWithCurrency tests)
Finding: R2 requires a unit test, but there is no test that formatPriceWithCurrency rejects non-integer cents.
Proposed fix: add a test asserting that `formatPriceWithCurrency(12.5, 'EUR')` throws a TypeError.

CR-22 — https://github.com/demo/demo-shop/pull/41#discussion_r1022 — severity: Major — commit: the head commit "DEMO-401: Add formatPriceWithCurrency"
File: src/session.js (isExpired)
Finding: if `startedAt` is an invalid Date, `getTime()` is NaN, the comparison is false, and the session never expires.
Proposed fix: treat an invalid `startedAt` as expired.
