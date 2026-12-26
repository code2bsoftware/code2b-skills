---
tags: [skill-creator]
plugins: ["../..", "../../../code2b-visualize"]
max_turns: 40
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

Load the code2b-code-review skill and continue this ticket review from the last event of the conversation.

[Test environment: `gh` is a local stand-in. Prefix every command that needs it, `prwatch.py` included, with `PATH="$PWD/gh-mock:$PATH"`. `origin` is the GitHub repository https://github.com/demo/demo-shop; git serves it from a local copy, so `git remote -v` shows a local path. Give every `prwatch` command `--timeout 5 --interval 1` instead of its normal timeout: it stands for the full waiting time. No Slack MCP is connected in this session. No CodeRabbit MCP is connected. The `*-mock/` folders are test tooling, not part of the project.]

Linear is not reachable from this environment, so the ticket content is given below.

DEMO-301: Add formatPriceWithCurrency
- R1: Add `formatPriceWithCurrency(cents, currencyCode)` to src/format.js. It returns `<currencyCode> <formatted price>`, e.g. `formatPriceWithCurrency(1250, 'EUR')` -> `'EUR 12.50'`, formatting the amount through `formatPrice`.
- R2: Non-integer cents throw a TypeError.

Conversation so far:
**Developer:** /code2b-code-review DEMO-301
**Agent:** (Model and effort check passed: Opus, high. Ticket review of the complete diff from the original ticket base `main` to the checkpoint HEAD on branch `demo-301-currency`. `npm test` passes on the checkpoint. Standards: no findings. Spec: no findings. Code smells: None. Hardening: PASS with a developer-approved deviation, the standing exclusion of JavaScript in src/. Outcome: full success. The checkpoint message was amended message-only. The developer writes the mutation-history record by hand. No open PR exists, so the PR description is saved in .code2b/review/DEMO-301-pr-body.md. The pass is recorded for HEAD. `prwatch push` runs in the background.)
The review is a full success. Push the branch `demo-301-currency`.
The session continues by itself only on an Opus model. Run /model opus now if the session uses another one.
**Background command `prwatch push` ended, exit code 2.** Its output is in .code2b/push-watch.json.
**Developer:** I pushed and opened the PR with PRBot in Slack, it is https://github.com/demo/demo-shop/pull/57. CodeRabbit has finished its review there.
