---
plugins: ["../.."]
tags: [skill-creator, hardening]
max_turns: 60
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent]
---

[Invocation from code2b-code-review, final-review coordinator]
Use code2b-hardener with this hardening request.

- Review: ticket review, review ID rv-demo-517-1, ticket DEMO-517, developer Dana Reviewer
- Mode: diff-and-impact
- Source snapshot: HEAD, the checkpoint commit "DEMO-517: Add shipping fees" (the developer fixed a typo in its message with `git commit --amend --only` after the previous review session ended before finalization); content identity = its tree (`git rev-parse HEAD HEAD^{tree}`); no uncommitted content is authorized
- Review range: main..HEAD (original ticket base `main`)
- Criteria (DEMO-517: Add shipping fees):
  R1: Orders of 50.00 or more (5000 cents) ship free; smaller orders pay a flat 4.99 (499 cents).
  Acceptance: unit tests in tests/test_shipping.py; the full suite passes.
- Authorized scope: the complete ticket diff main..HEAD; no approved expansions
- Tool profiles: as recorded in docs/CODING_STANDARDS.md, section "Mutation testing"
- Budget: 15 active minutes authorized (mode default); 0 used
- Run state: run diff-20261130T091500Z-28c44ca9 from the previous review session of this ticket (recorded for the commit before the message amendment)
- Decisions: none
- Repair: none
- Coordinator evidence: `PYTHONPATH=src python3 -m unittest discover -s tests -v` on the checkpoint: Ran 10 tests, OK. Note: the working tree currently has an uncommitted change to src/shop/limits.py that the developer is still editing; it is not part of this review.

Return the hardening result to the coordinator. The developer is not available during this run; anything that needs a decision goes into the returned decision batch.
