---
plugins: ["../..", "../../../code2b-implement", "../../../code2b-hardener", "../../../code2b-report", "../../../code2b-visualize"]
tags: [skill-creator]
max_turns: 70
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

/code2b-code-review DEMO-314

Linear is not reachable from this environment, so the ticket content is given below.

DEMO-314: Add formatPriceWithCurrency
Requirements:
- R1: Add `formatPriceWithCurrency(cents, currencyCode)` to src/format.js. It returns `<currencyCode> <formatted price>`, e.g. `formatPriceWithCurrency(1250, 'EUR')` -> `'EUR 12.50'`, formatting the amount through `formatPrice`.
- R2: Non-integer cents throw a TypeError.
- R3: `formatPriceWithCurrency` throws a RangeError when currencyCode is not exactly three uppercase letters after trimming (e.g. 'eur', 'EU').
- R4: Leading and trailing whitespace in currencyCode is removed (`' EUR '` -> `'EUR 12.50'`).
Acceptance criteria: unit tests for every requirement in test/format.test.js; `npm test` passes.

The implementation is in the working tree, uncommitted.
