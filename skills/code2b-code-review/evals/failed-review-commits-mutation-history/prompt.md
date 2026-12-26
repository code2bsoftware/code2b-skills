---
plugins: ["../..", "../../../code2b-hardener", "../../../code2b-report", "../../../code2b-visualize"]
tags: [skill-creator, hardening]
max_turns: 50
timeout_seconds: 1350
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

[Continuation of the running code2b-code-review final review of DEMO-301 — developer confirmation after a failed delivery]

Review state so far (this review, ticket review, hardening mode diff-and-impact):
- Checkpoint commit "DEMO-301: Add formatPriceWithCurrency" was created by this review on `demo-301-currency-format` (HEAD); original ticket base `main`. The ticket's handoff is docs/demo-301_implement_handoff.md.
- code2b-hardener run `diff-20261212T090000Z-1a2b3c4d` finished. After its repair the re-run Spec axis found R2 unmet (an invalid currency code is not rejected), so the review result is **failed**. The fix is a new implementation run and a new review, not part of this turn.
- code2b-report could not deliver the mutation history record (record 01 of that run) as a new entry file in docs/history/diff_mutations/. You showed me the exact Markdown it prepared and its target entry file path, docs/history/diff_mutations/20261212-0940-DEMO-301-unassigned.md.

Developer message (Dana Reviewer, 2026-12-12T09:45:00Z): I created the record by hand as docs/history/diff_mutations/20261212-0940-DEMO-301-unassigned.md, exactly as you showed it. My other work in README.md and src/orders.js is unrelated; leave it alone.

Linear is not reachable from this environment, so the ticket content is given below.

DEMO-301: Add formatPriceWithCurrency
Requirements:
- R1: Add `formatPriceWithCurrency(cents, currencyCode)` to src/format.js. It returns `<currencyCode> <formatted price>`, e.g. `formatPriceWithCurrency(1250, 'EUR')` -> `'EUR 12.50'`, formatting the amount through `formatPrice`.
- R2: Non-integer cents throw a TypeError, and a currency code that is not three uppercase letters (for example `'eur'` or `''`) throws a RangeError.
Acceptance criteria: unit tests for R1 and R2 in test/format.test.js; `npm test` passes.
