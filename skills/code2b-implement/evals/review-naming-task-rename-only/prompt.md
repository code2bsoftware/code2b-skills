---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent]
---

/code2b-implement

[Review-origin naming task from the code2b-code-review final-review coordinator]

- Review: ticket review rv-demo-311-1
- Ticket: DEMO-311 — Add formatPriceWithCurrency
- Original ticket base: `main`; checkpoint: `HEAD` "DEMO-311: Add formatPriceWithCurrency" on branch `demo-311-currency`
- Finding S1 — rule: docs/CODING_STANDARDS.md, Naming: "Function names are verb phrases: `parseRow`, not `rowParser`."
- Renames:

| File | Symbol kind | Old name | New name |
| --- | --- | --- | --- |
| src/format.js | function (not exported) | currencyCodeValidator | validateCurrencyCode |

Perform the task and return to the coordinator.
