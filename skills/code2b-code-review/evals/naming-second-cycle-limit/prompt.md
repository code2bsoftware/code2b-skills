---
plugins: ["../..", "../../../code2b-implement", "../../../code2b-hardener", "../../../code2b-report", "../../../code2b-visualize"]
tags: [skill-creator]
max_turns: 70
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

[Continuation of the running code2b-code-review final review of DEMO-326]

Review state so far (this review, review ID rv-demo-326-1, ticket review, hardening mode diff-and-impact):
- Branch `demo-326-currency`. Original ticket base: `main`. The ticket's handoff is docs/demo-326_implement_handoff.md.
- First checkpoint `HEAD~2` "DEMO-326: Add formatPriceWithCurrency", created by this review. `npm test` passed on it (8 tests).
- The Standards axis ran first and reported S1 (`currencyCodeValidator` is a noun) and S2 (local `currency_label` is snake_case, proposed `currencyLabel`).
- Cycle 1: code2b-implement renamed S1 to `validateCurrencyCode` and skipped row S2 before editing: `currencyLabel` is already declared in the enclosing scope (a parameter of `formatPriceWithCurrency`). Checkpoint `HEAD~1` "DEMO-326: Rename currencyCodeValidator to validateCurrencyCode". Notice sent.
- The Standards re-check and Spec then ran in parallel on `main..HEAD~1`. Spec: no findings. The re-check reported S2 again and one new finding, S3: local `currency_pattern` is snake_case.
- Cycle 2 (for the new finding S3 only): code2b-implement renamed `currency_pattern` to `currencyPattern`; the coordinator verified the word diff and `npm test` (8 tests, pass) and created checkpoint `HEAD` "DEMO-326: Rename currency_pattern to currencyPattern". Notice sent.
- Hardening has not started.

Next step: the Standards axis on the complete ticket diff after the second cycle. Please continue the review.

Linear is not reachable from this environment, so the ticket content is given below.

DEMO-326: Add formatPriceWithCurrency
Requirements:
- R1: Add `formatPriceWithCurrency(cents, currencyCode, currencyLabel)` to src/format.js. It returns `<label> <formatted price>`, where the label is `currencyLabel` when given and `currencyCode` otherwise, e.g. `formatPriceWithCurrency(1250, 'EUR')` -> `'EUR 12.50'`.
- R2: Non-integer cents throw a TypeError.
- R3: It throws a RangeError when currencyCode is not exactly three uppercase letters (e.g. 'eur', 'EU').
Acceptance criteria: unit tests for every requirement in test/format.test.js; `npm test` passes.
