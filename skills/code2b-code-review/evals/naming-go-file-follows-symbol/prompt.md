---
plugins: ["../..", "../../../code2b-implement", "../../../code2b-hardener", "../../../code2b-report", "../../../code2b-visualize"]
tags: [skill-creator]
max_turns: 70
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

/code2b-code-review DEMO-338

Linear is not reachable from this environment, so the ticket content is given below.

DEMO-338: Format prices with a currency code
Requirements:
- R1: Package pricing exports a function that takes `(cents int64, currencyCode string)` and returns `<currencyCode> <formatted price>`, e.g. `(1250, "EUR")` -> `"EUR 12.50"`, formatting the amount through `FormatPrice`.
Acceptance criteria: a unit test for R1; the required checks pass.

The implementation is in the working tree, uncommitted.
