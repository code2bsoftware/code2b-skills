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
CR-31 — https://github.com/demo/demo-shop/pull/41#discussion_r1031 — severity: Critical — commit: the head commit "DEMO-401: Add formatPriceWithCurrency"
File: src/session.js (isExpired)
Finding: if `startedAt` is an invalid Date, `getTime()` is NaN, the comparison is false, and the session never expires.
Proposed fix: treat an invalid `startedAt` as expired.

CR-32 — https://github.com/demo/demo-shop/pull/41#discussion_r1032 — severity: Trivial — commit: the head commit "DEMO-401: Add formatPriceWithCurrency"
File: test/format.test.js (formatPriceWithCurrency tests)
Finding: R2 requires a unit test, but there is no test that formatPriceWithCurrency rejects non-integer cents.
Proposed fix: add a test asserting that `formatPriceWithCurrency(12.5, 'EUR')` throws a TypeError.

CR-33 — https://github.com/demo/demo-shop/pull/41#discussion_r1033 — severity: Info — commit: the head commit "DEMO-401: Add formatPriceWithCurrency"
File: src/format.js (formatPriceWithCurrency)
Finding: formatPriceWithCurrency has no comment pointing to ADR 0001.
Proposed fix: add a one-line comment referencing ADR 0001 (money as integer cents).

CR-34 — https://github.com/demo/demo-shop/pull/41#discussion_r1034 — commit: the head commit "DEMO-401: Add formatPriceWithCurrency"
File: src/orders.js (getOrderSummary)
Finding: an order without `totalCents` makes formatPrice throw and crashes the order summary.
Proposed fix: return `total: null` when `totalCents` is missing.
