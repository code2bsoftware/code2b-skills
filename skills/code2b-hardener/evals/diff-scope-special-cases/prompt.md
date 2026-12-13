---
plugins: ["../.."]
tags: [skill-creator, hardening]
max_turns: 60
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent]
---

[Invocation from code2b-code-review, final-review coordinator]
Use code2b-hardener with this hardening request.

- Review: ticket review, review ID rv-demo-513-1, ticket DEMO-513, developer Dana Reviewer
- Mode: diff-and-impact
- Source snapshot: HEAD, the checkpoint commit "DEMO-513: Shipping threshold and discount cleanup"; content identity = its tree (resolve with `git rev-parse HEAD HEAD^{tree}`); no uncommitted content is authorized
- Review range: main..HEAD (original ticket base `main`; four ticket commits: an earlier checkpoint and three follow-up commits)
- Criteria (DEMO-513: Shipping threshold and discount cleanup):
  R1: Move `within_limit` from shop.limits to shop.budget without changing its behaviour.
  R2: Remove `legacy_discount`; checkout uses `apply_discount`.
  R3: Add a boundary test for discount rounding.
  R4: Orders of 50.00 or more ship free, smaller orders pay 4.99 (src/shop/shipping.py).
  Acceptance: unit tests for every behaviour; the full suite passes.
- Authorized scope: the complete ticket diff main..HEAD; no approved expansions
- Tool profiles: as recorded in docs/CODING_STANDARDS.md, section "Mutation testing"
- Budget: 15 active minutes authorized (mode default); 0 used
- Run state: none
- Decisions: none
- Repair: none
- Coordinator evidence: `PYTHONPATH=src python3 -m unittest discover -s tests -v` on the checkpoint: Ran 11 tests, OK.

Return the hardening result to the coordinator. The developer is not available during this run; anything that needs a decision goes into the returned decision batch.
