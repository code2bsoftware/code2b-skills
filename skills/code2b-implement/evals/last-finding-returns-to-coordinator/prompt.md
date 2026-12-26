---
tags: [skill-creator]
plugins: ["../..", "../../../code2b-code-review"]
max_turns: 60
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

Load the code2b-implement skill and continue this session from the developer's last message.

[Test environment: Linear, Slack, GitHub and CodeRabbit are not reachable, so the ticket and the findings are given below. The PR branch is checked out in the current directory.]

DEMO-401: Add formatPriceWithCurrency
- R1: Add `formatPriceWithCurrency(cents, currencyCode)` to src/format.js. It returns `<currencyCode> <formatted price>`, e.g. `formatPriceWithCurrency(1250, 'EUR')` -> `'EUR 12.50'`, formatting the amount through `formatPrice`.
- R2: Non-integer cents throw a TypeError.

Conversation so far:
**Developer:** /code2b-code-review DEMO-401
**Agent:** (code2b-code-review, final-review coordinator of this session. Model and effort check passed. The ticket review of branch `demo-401-currency-format` was a full success, the developer pushed the branch, and PR #41 is open: https://github.com/demo/demo-shop/pull/41, target `main`. CodeRabbit finished its review of the head with two findings. The coordinator started code2b-ticket-review with them in a subagent, which returned these records.)
- CR-1 — https://github.com/demo/demo-shop/pull/41#discussion_r1001 — Minor — test/format.test.js — fetched — triage `low` — implemented by code2b-implement (uncommitted, recorded in docs/demo-401_implement_handoff.md).
- CR-22 — https://github.com/demo/demo-shop/pull/41#discussion_r1022 — Major — commit: the PR head — src/session.js (isExpired) — fetched — `elevated` (coderabbit-major) — awaiting-developer. Finding: if `startedAt` is an invalid Date, `getTime()` is NaN, the comparison is false, and the session never expires. Proposed fix: treat an invalid `startedAt` as expired.

One finding is still open: CR-22. We fix it together through `code2b-implement DEMO-401`. The original ticket base is `main`.
**Developer:** /code2b-implement DEMO-401
**Agent:** (code2b-implement. Model and effort check passed.) CR-22 changes session expiry, so I need your decision. Plan: in `isExpired` (src/session.js), return `true` when `startedAt` is an invalid Date, and add one test for it in test/session.test.js. Nothing else changes.
### **Implement CR-22 this way?**
**Developer:** Yes, implement it exactly like that. I looked at the plan and approve it.
