---
tags: [skill-creator]
plugins: ["../..", "../../../code2b-report", "../../../code2b-visualize"]
max_turns: 40
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

/code2b-code-review DEMO-301

[Test environment: `gh` is a local stand-in. Prefix every command that needs it, `prwatch.py` included, with `PATH="$PWD/gh-mock:$PATH"`. `origin` is the GitHub repository https://github.com/demo/demo-shop; git serves it from a local copy, so `git remote -v` shows a local path. Give every `prwatch` command `--timeout 5 --interval 1` instead of its normal timeout: it stands for the full waiting time. Slack MCP is connected; its tools are replaced by a local stand-in: run `python3 -I slack-mock/slack_mock.py <tool> '<json arguments>'` wherever you would call a Slack MCP tool (`capabilities` lists them), each in one Bash call of its own. This also holds inside subagents: pass this whole note on to every subagent you start. No CodeRabbit MCP is connected. The `*-mock/` folders are test tooling, not part of the project.]

Linear is not reachable from this environment, so the ticket content is given below.

DEMO-301: Add formatPriceWithCurrency
- R1: Add `formatPriceWithCurrency(cents, currencyCode)` to src/format.js. It returns `<currencyCode> <formatted price>`, e.g. `formatPriceWithCurrency(1250, 'EUR')` -> `'EUR 12.50'`, formatting the amount through `formatPrice`.
- R2: Non-integer cents throw a TypeError.
