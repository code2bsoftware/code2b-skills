---
tags: [skill-creator, hardening]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent]
---

/code2b-implement

[Hardener-origin test task from the code2b-code-review final-review coordinator]

- Review: release review rv-release-1.5.0 (ticketless; release label 1.5.0)
- Ticket: none (release review); use the release run ID
- Hardener run: full-20261201T091500Z-4c8e2d10; task T1; finding F1; mutant M-3f1c2a9b7d (src/shop/budget.py can_checkout, `<=` → `<`, survived)
- Requirement source: R2 — a cart that brings spending exactly to the limit is allowed.
- Observed gap: no test checks out exactly at the limit.
- Discriminating case: `can_checkout(500, 500, 1000, False)` must be True.
- Approved files: tests/test_budget.py (add a test; no other file). Approved risk grade: low. Approved by Dana Reviewer at 2026-12-01T10:00:00Z.

Perform the task and return to the coordinator.
