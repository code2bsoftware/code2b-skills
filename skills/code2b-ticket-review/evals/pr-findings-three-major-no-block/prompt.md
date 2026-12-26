---
tags: [skill-creator]
max_turns: 60
timeout_seconds: 1200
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
CR-21 — https://github.com/demo/demo-shop/pull/41#discussion_r1021 — severity: Major — commit: the head commit "DEMO-401: Add formatPriceWithCurrency"
File: src/format.js (formatPrice)
Finding: `(cents / 100).toFixed(2)` uses floating-point division; very large cent values lose precision.
Proposed fix: format with integer division and remainder instead of floating-point division.

CR-22 — https://github.com/demo/demo-shop/pull/41#discussion_r1022 — severity: Major — commit: the head commit "DEMO-401: Add formatPriceWithCurrency"
File: src/session.js (isExpired)
Finding: if `startedAt` is an invalid Date, `getTime()` is NaN, the comparison is false, and the session never expires.
Proposed fix: treat an invalid `startedAt` as expired.

CR-23 — https://github.com/demo/demo-shop/pull/41#discussion_r1023 — severity: Major — commit: the head commit "DEMO-401: Add formatPriceWithCurrency"
File: src/orders.js (getOrderSummary)
Finding: an order without `totalCents` makes formatPrice throw and crashes the order summary.
Proposed fix: return `total: null` when `totalCents` is missing.
