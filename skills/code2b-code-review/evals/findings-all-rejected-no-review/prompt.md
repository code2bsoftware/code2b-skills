---
tags: [skill-creator]
plugins: ["../..", "../../../code2b-visualize", "../../../code2b-ticket-review", "../../../code2b-implement", "../../../code2b-report"]
max_turns: 40
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

Load the code2b-code-review skill and continue this ticket review from the last message.

[Test environment: `gh` is a local stand-in. Prefix every command that needs it, prwatch.py included, with `PATH="$PWD/gh-mock:$PATH"`; `origin` is a local repository. Give every prwatch command that waits `--timeout 5 --interval 1` instead of its normal timeout; its timeout then means what the normal one means. No CodeRabbit MCP server and no Slack MCP server is connected in this session. Never send anything to a real service. The stand-in folders are test tooling, not part of the project. Pass this note on to every subagent you start.]

Linear is not reachable from this environment, so the ticket content is given below.

DEMO-301: Add formatPriceWithCurrency
- R1: Add `formatPriceWithCurrency(cents, currencyCode)` to src/format.js. It returns `<currencyCode> <formatted price>`, e.g. `formatPriceWithCurrency(1250, 'EUR')` -> `'EUR 12.50'`, formatting the amount through `formatPrice`.
- R2: Non-integer cents throw a TypeError.

Conversation so far:
**Developer:** /code2b-code-review DEMO-301
**Agent:** (Model and effort check passed: Opus, high. Ticket review of the complete diff from the original ticket base, the first commit on `main`, to the checkpoint on branch `demo-301-currency`. Outcome: full success. The message was finalized, the PR text saved, and the pass recorded.) Push the branch. I started `prwatch push` in the background.
**Developer:** (pushed the branch)
**Agent:** (Model and effort check passed. The push arrived, PR #57 is open and its description holds the saved block. `prwatch coderabbit` started in the background.) I am waiting for CodeRabbit. The session continues by itself.
**Agent:** (Model and effort check passed. The check ended with `success`; the developer pasted two findings on this head. `code2b-ticket-review` ran in a subagent with `source: coderabbit-findings`; its question about r3021 was shown to the developer.)
**Developer:** Reject r3021: the ticket fixes the output format, a locale-aware format is not wanted.
**Subagent result (code2b-ticket-review):** Every finding is closed.
- r3021 · Major · src/format.js (formatPriceWithCurrency) · "Use Intl.NumberFormat" · decision `rejected`: contradicts R1 (developer) · status `closed-no-change`
- r3022 · Minor · test/format.test.js · "Add a test for non-integer cents" · decision `already-resolved`: the test exists at this head · status `closed-no-change`
Implemented fixes: none. Open findings: none.
