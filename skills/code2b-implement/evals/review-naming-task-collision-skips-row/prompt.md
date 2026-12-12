---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent]
---

/code2b-implement

[Review-origin naming task from the code2b-code-review final-review coordinator]

- Review: ticket review rv-demo-317-1
- Ticket: DEMO-317 — Add formatPriceWithCurrency
- Original ticket base: `main`; checkpoint: `HEAD` "DEMO-317: Add formatPriceWithCurrency" on branch `demo-317-currency`
- Cycle: 1
- Renames:

| Finding | Rule | Kind | File | Old name | New name | Reference files | String references | File move |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S1 | docs/CODING_STANDARDS.md, Naming: "Function names are verb phrases" | function | src/format.js | currencyCodeValidator | validateCurrencyCode | src/format.js | none | none |
| S2 | docs/CODING_STANDARDS.md, Naming: "camelCase" | local variable | src/format.js | currency_pattern | currencyPattern | src/format.js | none | none |

Perform the task and return to the coordinator.
