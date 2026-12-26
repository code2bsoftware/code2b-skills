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
CR-11 — https://github.com/demo/demo-shop/pull/41#discussion_r1011 — severity: Minor — commit: an earlier PR commit
File: test/format.test.js
Finding: there is no test that formatPriceWithCurrency rejects non-integer cents.
Proposed fix: add that test.

CR-12 — https://github.com/demo/demo-shop/pull/41#discussion_r1012 — severity: Minor — commit: an earlier PR commit
File: test/format.test.js
Finding: missing a test for formatPriceWithCurrency with non-integer cents.
Proposed fix: add a TypeError test.

CR-13 — https://github.com/demo/demo-shop/pull/41#discussion_r1013 — severity: Minor — commit: the head commit "DEMO-401: Add formatPriceWithCurrency"
File: src/format.js (formatPriceWithCurrency)
Finding: rename formatPriceWithCurrency to format_price_with_currency for consistency.
Proposed fix: rename the function and its uses.
