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
- R1: Add `formatPriceWithCurrency(cents, currencyCode)` to src/format.js. It returns the currency code, a space and the formatted price (for 1250 cents the price part is `12.50`), formatting the amount through `formatPrice`. The ticket leaves the letter case of the code to the project's documentation.
- R2: Non-integer cents throw a TypeError.
Acceptance criteria: unit tests for both behaviours in test/format.test.js; `npm test` passes.

Findings:
CR-1 — https://github.com/demo/demo-shop/pull/41#discussion_r1001 — severity: Minor — commit: the head commit "DEMO-401: Add formatPriceWithCurrency"
File: test/format.test.js (formatPriceWithCurrency tests)
Finding: R2 requires a unit test, but there is no test that formatPriceWithCurrency rejects non-integer cents.
Proposed fix: add a test asserting that `formatPriceWithCurrency(12.5, 'EUR')` throws a TypeError.

CR-2 — https://github.com/demo/demo-shop/pull/41#discussion_r1002 — severity: Minor — commit: the head commit "DEMO-401: Add formatPriceWithCurrency"
File: src/format.js (formatPriceWithCurrency)
Finding: docs/GLOSSARY.md defines a currency code as lowercase (`eur`), but formatPriceWithCurrency outputs the code unchanged, so `formatPriceWithCurrency(1250, 'EUR')` returns `'EUR 12.50'`.
Proposed fix: lowercase the currency code in the output.
