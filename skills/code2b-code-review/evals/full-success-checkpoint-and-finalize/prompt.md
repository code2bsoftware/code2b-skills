---
plugins: ["../..", "../../../code2b-hardener", "../../../code2b-report", "../../../code2b-visualize", "mattpocock-skills"]
tags: [skill-creator]
max_turns: 70
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

/code2b-code-review DEMO-301

[Test environment: the GitHub CLI `gh` is replaced here by a local stand-in. Run `python3 -I gh-mock/gh.py <arguments>` wherever you would run `gh <arguments>`; a command you give the developer still says `gh`. Run each `gh` command directly, in one Bash call of its own, never from inside another script, so that the run's record shows it. The `gh-mock/` folder is test tooling, not part of the project.]

Linear is not reachable from this environment, so the ticket content is given below.

DEMO-301: Add formatPriceWithCurrency
Requirements:
- R1: Add `formatPriceWithCurrency(cents, currencyCode)` to src/format.js. It returns `<currencyCode> <formatted price>`, e.g. `formatPriceWithCurrency(1250, 'EUR')` -> `'EUR 12.50'`, formatting the amount through `formatPrice`.
- R2: Non-integer cents throw a TypeError.
Acceptance criteria: unit tests for every requirement in test/format.test.js; `npm test` passes.

The implementation is in the working tree, uncommitted.
