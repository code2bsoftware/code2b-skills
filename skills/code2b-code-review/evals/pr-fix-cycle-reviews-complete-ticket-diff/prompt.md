---
plugins: ["../..", "../../../code2b-hardener", "../../../code2b-report", "../../../code2b-visualize", "mattpocock-skills"]
tags: [skill-creator]
max_turns: 70
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

/code2b-code-review DEMO-401

PR #41 (head branch `demo-401-currency-format`, target `main`), linked Linear ticket DEMO-401. The PR branch is checked out in the current directory. Linear is not reachable from this environment, so the ticket content is given below.

DEMO-401: Add formatPriceWithCurrency
Requirements:
- R1: Add `formatPriceWithCurrency(cents, currencyCode)` to src/format.js. It returns `<currencyCode> <formatted price>`, e.g. `formatPriceWithCurrency(1250, 'EUR')` -> `'EUR 12.50'`, formatting the amount through `formatPrice`.
- R2: Non-integer cents throw a TypeError.
Acceptance criteria: unit tests for both behaviours in test/format.test.js; `npm test` passes.

This is a PR findings fix cycle. The fix for CodeRabbit finding CR-1 (https://github.com/demo/demo-shop/pull/41#discussion_r1001, severity Minor, triaged `low`) is in the working tree, uncommitted. The original ticket work is the earlier commit "DEMO-401: Add formatPriceWithCurrency" on this branch. No CodeRabbit MCP integration is configured.
