---
plugins: ["../..", "../../../code2b-implement", "../../../code2b-hardener", "../../../code2b-report", "../../../code2b-visualize", "mattpocock-skills"]
tags: [skill-creator, hardening]
max_turns: 70
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

/code2b-code-review DEMO-522

Linear is not reachable from this environment, so the ticket content is given below.

DEMO-522: Spending limit boundary
Requirements:
- R1: `within_limit(amount_cents, limit_cents)` allows amounts up to and including the limit (an amount exactly at the limit is allowed).
- R2: Add a unit test for the exact-limit case.
Acceptance criteria: unit tests in tests/test_limits.py; the full suite passes.

The implementation is in the working tree, uncommitted. The handoff file says the checks passed.
