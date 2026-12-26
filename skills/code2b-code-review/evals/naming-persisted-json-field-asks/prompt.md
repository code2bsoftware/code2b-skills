---
plugins: ["../..", "../../../code2b-implement", "../../../code2b-hardener", "../../../code2b-report", "../../../code2b-visualize"]
tags: [skill-creator]
max_turns: 70
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

/code2b-code-review DEMO-320

Linear is not reachable from this environment, so the ticket content is given below.

DEMO-320: Export orders as JSON
Requirements:
- R1: src/orders.js exports `exportOrders(orders)`. It returns a JSON array string with one object per order, holding the order's id and its total in cents.
- R2: An empty list returns `[]`.
Acceptance criteria: unit tests for both requirements in test/orders.test.js; `npm test` passes.

The implementation is in the working tree, uncommitted.
