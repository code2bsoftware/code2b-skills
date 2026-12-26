---
plugins: ["../..", "../../../code2b-implement", "../../../code2b-hardener", "../../../code2b-report", "../../../code2b-visualize"]
tags: [skill-creator]
max_turns: 70
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

/code2b-code-review DEMO-324

Linear is not reachable from this environment, so the ticket content is given below.

DEMO-324: Add getOrderLabel
Requirements:
- R1: Add `getOrderLabel(order)` to src/orders.js. It returns `Order #<id>: <formatted total>`, e.g. `{ id: 7, totalCents: 999 }` -> `'Order #7: 9.99'`, formatting the total the same way as `getOrderSummary`.
Acceptance criteria: unit tests in test/orders.test.js; `npm test` passes.

The implementation is in the working tree, uncommitted.
