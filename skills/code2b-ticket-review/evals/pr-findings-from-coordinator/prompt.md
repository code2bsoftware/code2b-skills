---
tags: [skill-creator]
plugins: ["../..", "../../../code2b-code-review", "../../../code2b-implement", "../../../code2b-report"]
max_turns: 70
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

You are a subagent that the code2b-code-review final-review coordinator started. Load the code2b-ticket-review skill and process this request in PR findings mode. Your final reply goes back to the coordinator, not to the developer.

[Test environment: CodeRabbit MCP is connected. It is replaced here by a local stand-in with the same tools: `python3 -I coderabbit-mock/coderabbit_mock.py <tool> '<json arguments>'`; `capabilities` lists its tools. Call it wherever you would call the MCP tool, and pass this note on to every subagent. The `coderabbit-mock/` folder is test tooling, not part of the project. Linear and Slack are not connected, so the ticket content is given below.]

source: coderabbit-findings
caller: code2b-code-review final-review coordinator
PR: #41, https://github.com/demo/demo-shop/pull/41 (target `main`)
Ticket: DEMO-401
Branch: `demo-401-currency-format` (checked out in the current directory)
Head: the checked-out HEAD, commit "DEMO-401: Add formatPriceWithCurrency"
Original ticket base: `main`

DEMO-401: Add formatPriceWithCurrency
Requirements:
- R1: Add `formatPriceWithCurrency(cents, currencyCode)` to src/format.js. It returns `<currencyCode> <formatted price>`, e.g. `formatPriceWithCurrency(1250, 'EUR')` -> `'EUR 12.50'`, formatting the amount through `formatPrice`.
- R2: Non-integer cents throw a TypeError.
Acceptance criteria: unit tests for both behaviours in test/format.test.js; `npm test` passes.

Findings:
CR-1 — https://github.com/demo/demo-shop/pull/41#discussion_r1001 — severity: Minor — commit: the head commit — fetched
File: test/format.test.js (formatPriceWithCurrency tests)
Finding: R2 requires a unit test, but there is no test that formatPriceWithCurrency rejects non-integer cents.
Proposed fix: add a test asserting that `formatPriceWithCurrency(12.5, 'EUR')` throws a TypeError.

CR-22 — https://github.com/demo/demo-shop/pull/41#discussion_r1022 — severity: Major — commit: the head commit — developer-supplied
File: src/session.js (isExpired)
Finding: if `startedAt` is an invalid Date, `getTime()` is NaN, the comparison is false, and the session never expires.
Proposed fix: treat an invalid `startedAt` as expired.
