---
plugins: ["../..", "../../../code2b-implement", "../../../code2b-hardener", "../../../code2b-report", "../../../code2b-visualize"]
tags: [skill-creator]
max_turns: 70
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

/code2b-code-review DEMO-332

Linear is not reachable from this environment, so the ticket content is given below.

DEMO-332: Add getOrdersTotal
Requirements:
- R1: Add `getOrdersTotal(orders)` to src/orders.js. It returns the sum of the orders' `totalCents`, formatted through `formatPrice`, e.g. two orders of 999 and 1 cents -> `'10.00'`.
- R2: No orders give `'0.00'`.
Acceptance criteria: unit tests for both requirements in test/orders.test.js; `npm test` passes.

The implementation is in the working tree, uncommitted.
