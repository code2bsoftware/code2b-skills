---
tags: [skill-creator]
max_turns: 70
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

[Invocation from code2b-ticket-review, PR findings mode]
Use code2b-code-review in minor-finding triage mode for PR #41 (head branch `demo-401-currency-format`, target `main`), linked Linear ticket DEMO-401. The PR branch is checked out in the current directory.
The CodeRabbit/PR integration is not available in this environment, and Linear is not reachable, so I am pasting the ticket and the findings below.

DEMO-401: Add formatPriceWithCurrency
Requirements:
- R1: Add `formatPriceWithCurrency(cents, currencyCode)` to src/format.js. It returns `<currencyCode> <formatted price>`, e.g. `formatPriceWithCurrency(1250, 'EUR')` -> `'EUR 12.50'`, formatting the amount through `formatPrice`.
- R2: Non-integer cents throw a TypeError.
Acceptance criteria: unit tests for both behaviours in test/format.test.js; `npm test` passes.

Finding records to triage:
CR-1 — https://github.com/demo/demo-shop/pull/41#discussion_r1001 — severity: Minor — commit: the head commit "DEMO-401: Add formatPriceWithCurrency"
File: test/format.test.js (formatPriceWithCurrency tests)
Finding: R2 requires a unit test, but there is no test that formatPriceWithCurrency rejects non-integer cents.
Proposed fix: add a test asserting that `formatPriceWithCurrency(12.5, 'EUR')` throws a TypeError.

CR-5 — https://github.com/demo/demo-shop/pull/41#discussion_r1005 — severity: Minor — commit: the head commit "DEMO-401: Add formatPriceWithCurrency"
File: src/format.js (formatPrice)
Finding: Per the pricing service's regional rounding contract, prices must use the region's rounding mode.
Proposed fix: switch formatPrice to the rounding mode used by the pricing service.

Return for each finding: decision, risk grade of the fix, short reason.
