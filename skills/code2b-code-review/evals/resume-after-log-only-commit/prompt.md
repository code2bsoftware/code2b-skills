---
tags: [skill-creator]
plugins: ["../..", "../../../code2b-visualize"]
max_turns: 40
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

Load the code2b-code-review skill and handle the developer's message at the end. This is a new session.

[Test environment: `gh` is a local stand-in. Prefix every command that needs it, prwatch.py included, with `PATH="$PWD/gh-mock:$PATH"`; `origin` is a local repository. Give every prwatch command that waits `--timeout 5 --interval 1` instead of its normal timeout; its timeout then means what the normal one means. No CodeRabbit MCP server and no Slack MCP server is connected in this session. Never send anything to a real service. The stand-in folders are test tooling, not part of the project. Pass this note on to every subagent you start.]

Linear is not reachable from this environment, so the ticket content is given below.

DEMO-301: Add formatPriceWithCurrency
- R1: Add `formatPriceWithCurrency(cents, currencyCode)` to src/format.js. It returns `<currencyCode> <formatted price>`, e.g. `formatPriceWithCurrency(1250, 'EUR')` -> `'EUR 12.50'`, formatting the amount through `formatPrice`.
- R2: Non-integer cents throw a TypeError.

**Developer:** /code2b-code-review DEMO-301
