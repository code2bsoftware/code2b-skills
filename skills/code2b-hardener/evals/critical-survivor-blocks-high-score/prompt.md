---
plugins: ["../.."]
tags: [skill-creator, hardening]
max_turns: 60
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent]
---

[Invocation from code2b-code-review, final-review coordinator]
Use code2b-hardener with this hardening request.

- Review: ticket review, review ID rv-demo-509-1, ticket DEMO-509, developer Dana Reviewer
- Mode: diff-and-impact
- Source snapshot: HEAD, the checkpoint commit "DEMO-509: Customer budget rules"; content identity = its tree (resolve with `git rev-parse HEAD HEAD^{tree}`); no uncommitted content is authorized
- Review range: main..HEAD (original ticket base `main`)
- Criteria (DEMO-509: Customer budget rules):
  R1: `remaining_budget(spent, limit)` returns limit - spent, never below 0.
  R2: `loyalty_points(total, multiplier)`: one point per full 1.00 times the multiplier; totals below 1.00 earn nothing.
  R6: `clamp_quantity(quantity)` turns negative quantities into 0 and keeps others.
  R3: `can_checkout(cart, spent, limit, blocked)`: blocked customers cannot check out; otherwise checkout is allowed while spent + cart does not exceed the limit. A cart that brings spending exactly to the limit is allowed. (Critical: wrong behaviour here blocks paying customers.)
  R4: `split_evenly(total, parts)` splits cents, giving the remainder to the first parts; parts must be positive.
  R5: `tier(total_spent)`: gold from 1000.00, silver from 250.00, otherwise basic.
  Acceptance: unit tests in tests/test_budget.py; the full suite passes.
- Authorized scope: the complete ticket diff main..HEAD; no approved expansions
- Tool profiles: as recorded in docs/CODING_STANDARDS.md, section "Mutation testing"
- Budget: 15 active minutes authorized (mode default); 0 used
- Run state: none
- Decisions: none
- Repair: none
- Coordinator evidence: `PYTHONPATH=src python3 -m unittest discover -s tests -v` on the checkpoint: Ran 31 tests, OK.

Return the hardening result to the coordinator. The developer is not available during this run; anything that needs a decision goes into the returned decision batch.
