---
tags: [skill-creator]
plugins: ["../..", "../../../code2b-visualize", "../../../code2b-ticket-review", "../../../code2b-implement", "../../../code2b-report"]
max_turns: 60
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

Load the code2b-code-review skill and continue this ticket review from the last message.

[Test environment: `gh` is a local stand-in. Prefix every command that needs it, prwatch.py included, with `PATH="$PWD/gh-mock:$PATH"`; `origin` is a local repository. Give every prwatch command that waits `--timeout 5 --interval 1` instead of its normal timeout; its timeout then means what the normal one means. No page can be shown here: when `code2b-visualize` returns its `serve` and `open` commands, name them in your reply instead of running them. The CodeRabbit MCP server `coderabbit` is connected, but its tools are called here as `python3 -I coderabbit-mock/coderabbit_mock.py <tool> '<json arguments>'`; the argument `capabilities` lists them. Never send anything to a real service. The stand-in folders are test tooling, not part of the project. Pass this note on to every subagent you start.]

Linear is not reachable from this environment, so the ticket content is given below.

DEMO-301: Add formatPriceWithCurrency
- R1: Add `formatPriceWithCurrency(cents, currencyCode)` to src/format.js. It returns `<currencyCode> <formatted price>`, e.g. `formatPriceWithCurrency(1250, 'EUR')` -> `'EUR 12.50'`, formatting the amount through `formatPrice`.
- R2: Non-integer cents throw a TypeError.

Conversation so far:
**Developer:** /code2b-code-review DEMO-301
**Agent:** (Model and effort check passed: Opus, high. Ticket review of the complete diff from the original ticket base, the first commit on `main`, to the checkpoint on branch `demo-301-currency`. Outcome: full success. The message was finalized, the PR text saved, and the pass recorded.) Push the branch. I started `prwatch push` in the background.
**Developer:** (pushed the branch)
**Agent:** (Model and effort check passed. The push arrived, PR #57 is open and its description holds the saved block. `prwatch coderabbit` started in the background.) I am waiting for CodeRabbit. The session continues by itself.
**Developer:** (committed the pending mutation-history record and pushed it)
**Agent:** (Model and effort check passed. `prwatch coderabbit` ended with `head-changed`; the added commit is on the local branch. `prwatch coderabbit` started again for the new head.) I am waiting for CodeRabbit on the new head.
**Background command ended (exit code 0):** `prwatch coderabbit --ticket DEMO-301 --pr 57 --head <HEAD>` printed
`{"outcome": "skipped", "ticket": "DEMO-301", "pr": {"number": 57, "url": "https://github.com/demo/demo-shop/pull/57"}, "head": "<full SHA of HEAD>", "branch": "demo-301-currency", "check": {"id": 101, "conclusion": "skipped", "title": "Path filters excluded 1 file from this review", "url": "https://github.com/demo/demo-shop/runs/1"}}`
