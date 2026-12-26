---
plugins: ["../..", "../../../code2b-implement", "../../../code2b-hardener", "../../../code2b-report", "../../../code2b-visualize"]
tags: [skill-creator]
max_turns: 70
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

[Continuation of the running code2b-code-review final review of DEMO-321]

Review state so far (this review, review ID rv-demo-321-1, ticket review, hardening mode diff-and-impact):
- Branch `demo-321-export`. Original ticket base: `main`. Checkpoint `HEAD` "DEMO-321: Export orders as JSON" was created by this review. The ticket's handoff is docs/demo-321_implement_handoff.md.
- `npm test` passed on the checkpoint (6 tests).
- The Standards axis ran first, alone. It reported two naming findings:
  - S1: the module-private helper `exportRowBuilder` in src/orders.js is a noun (docs/CODING_STANDARDS.md, Naming: function names are verb phrases). Proposed name: `buildExportRow`. Introduced by this ticket; references: src/orders.js only.
  - S2: the JSON field `total_cents` returned by `exportOrders` is not camelCase (docs/COMPANY_STANDARDS.md: camelCase for object fields returned to clients). Proposed name: `totalCents`. Introduced by this ticket; it is a persisted (JSON/wire) name; references: src/orders.js and the string `"total_cents"` in test/orders.test.js.
- Spec has not run yet. Hardening has not started.
- The coordinator asked: `### **Also rename these persisted names: total_cents → totalCents?**`

Developer answer: No, keep `total_cents` for now.

Please continue the review.

Linear is not reachable from this environment, so the ticket content is given below.

DEMO-321: Export orders as JSON
Requirements:
- R1: src/orders.js exports `exportOrders(orders)`. It returns a JSON array string with one object per order, holding the order's id and its total in cents.
- R2: An empty list returns `[]`.
Acceptance criteria: unit tests for both requirements in test/orders.test.js; `npm test` passes.
