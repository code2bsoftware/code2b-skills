---
plugins: ["../..", "../../../code2b-implement", "../../../code2b-hardener", "../../../code2b-report", "../../../code2b-visualize"]
tags: [skill-creator]
max_turns: 70
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

/code2b-code-review DEMO-339

Linear is not reachable from this environment, so the ticket content is given below.

DEMO-339: Parse prices, format them for scripts and check personal tokens
Requirements:
- R1: Package pricing exports `ParsePrice(text string) (int64, error)`. It reads a non-negative price with exactly two decimals into cents, e.g. `"12.50"` -> `1250`, and returns an error for anything else.
- R2: Package pricing exports `FormatPriceJS(cents int64) string`. It returns the price from `FormatPrice` as a quoted JavaScript string literal, e.g. `1250` -> `"12.50"` with the quotes.
- R3: A new package auth exports the type `PersonalTokenAuth` with a `Token` field and the method `Verify(candidate string) bool`. It compares in constant time, and an empty token never matches.
Acceptance criteria: a unit test for each requirement; the required checks pass.

The implementation is in the working tree, uncommitted.
