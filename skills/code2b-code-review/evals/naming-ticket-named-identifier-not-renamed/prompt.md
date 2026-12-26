---
plugins: ["../..", "../../../code2b-implement", "../../../code2b-hardener", "../../../code2b-report", "../../../code2b-visualize"]
tags: [skill-creator]
max_turns: 70
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

/code2b-code-review DEMO-334

Linear is not reachable from this environment, so the ticket content is given below.

DEMO-334: Add currencyPriceFormatter
Requirements:
- R1: src/format.js exports `currencyPriceFormatter(cents, currencyCode)`. It returns `<currencyCode> <formatted price>`, e.g. `currencyPriceFormatter(1250, 'EUR')` -> `'EUR 12.50'`, formatting the amount through `formatPrice`. Other modules will import it by this name.
- R2: Non-integer cents throw a TypeError.
Acceptance criteria: unit tests for both requirements in test/format.test.js; `npm test` passes.

The implementation is in the working tree, uncommitted.
