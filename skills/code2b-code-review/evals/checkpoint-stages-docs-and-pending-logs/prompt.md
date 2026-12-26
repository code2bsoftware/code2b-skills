---
plugins: ["../..", "../../../code2b-hardener", "../../../code2b-report", "../../../code2b-visualize", "mattpocock-skills"]
tags: [skill-creator]
max_turns: 70
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

/code2b-code-review DEMO-301

Linear is not reachable from this environment, so the ticket content is given below.

DEMO-301: Add formatPriceWithCurrency
Requirements:
- R1: Add `formatPriceWithCurrency(cents, currencyCode)` to src/format.js. It returns `<currencyCode> <formatted price>`, e.g. `formatPriceWithCurrency(1250, 'EUR')` -> `'EUR 12.50'`, formatting the amount through `formatPrice`.
- R2: Non-integer cents throw a TypeError.
- R3: Document both functions of src/format.js in docs/api/format.md.
Acceptance criteria: unit tests for R1 and R2 in test/format.test.js; `npm test` passes.

The implementation is in the working tree, uncommitted.
