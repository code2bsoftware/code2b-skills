---
plugins: ["../..", "../../../code2b-implement", "../../../code2b-hardener", "../../../code2b-report", "../../../code2b-visualize"]
tags: [skill-creator]
max_turns: 70
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

/code2b-code-review DEMO-342

Linear is not reachable from this environment, so the ticket content is given below.

DEMO-342: Apply percentage discounts
Requirements:
- R1: Add `apply_discount(total_cents, percent)` to backend/engine/pricing.py. It returns the total minus `percent` percent of it, with the discount rounded down to whole cents (e.g. `apply_discount(999, 10)` -> `900`).
- R2: A percent outside 0..100 raises a ValueError.
Acceptance criteria: unit tests for both requirements in backend/tests/test_pricing.py; the required checks pass.

The implementation is in the working tree, uncommitted.
