---
plugins: ["../..", "../../../code2b-hardener", "../../../code2b-report", "../../../code2b-visualize"]
tags: [skill-creator]
max_turns: 70
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

/code2b-code-review DEMO-305

Linear is not reachable from this environment, so the ticket content is given below.

DEMO-305: Add currency and symbol price formatting
Requirements:
- R1: Add `formatPriceWithCurrency(cents, currencyCode)` to src/format.js returning e.g. 'EUR 12.50'.
- R2: Add `formatPriceWithSymbol(cents, symbol)` to src/format.js returning e.g. '€12.50'.
- R3: Non-integer cents throw a TypeError in both functions.
Acceptance criteria: unit tests for every requirement in test/format.test.js; `npm test` passes.

The implementation is in the working tree, uncommitted.
