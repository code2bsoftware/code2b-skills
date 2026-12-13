---
plugins: ["../.."]
tags: [skill-creator, hardening]
max_turns: 60
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent]
---

[Invocation from code2b-code-review, final-review coordinator]
Use code2b-hardener with this hardening request.

- Review: ticket review, review ID rv-demo-512-1, ticket DEMO-512, developer Dana Reviewer
- Mode: diff-and-impact
- Source snapshot: HEAD, the new checkpoint commit "DEMO-512: Customer pricing rules" created after the repair; content identity = its tree (`git rev-parse HEAD HEAD^{tree}`). The previous snapshot was HEAD~1.
- Review range: main..HEAD (original ticket base `main`)
- Criteria (DEMO-512: Customer pricing rules):
  R1: Orders of 50.00 or more ship free; smaller orders pay 4.99.
  R2: Tax is split across order lines; remainder cents go to the first lines.
  R3: Saturday (weekday 5) and Sunday (6) carry a 3% surcharge.
  R4: Customers of 5 or more years get 5% off large orders, 2 or more years get 2%.
  R5: Prices never go below 0. R6-R9: coupons (max two), refunds, installments, EU tax rate as implemented in src/shop/pricing_rules.py.
  Acceptance: the full suite passes.
- Authorized scope: the complete ticket diff main..HEAD; no approved expansions
- Tool profiles: as recorded in docs/CODING_STANDARDS.md, section "Mutation testing"
- Budget: 15 active minutes authorized (mode default); 6.0 counted minutes used before the repair (decision wait and implementation are not counted).
- Run state: existing run diff-20261130T091500Z-357797e0 (parent run diff-20261127T140000Z-0f3a9c21 from the previous review session, whose attempts are carried in the manifest)
- Decisions: D1 approved earlier (task T1 for F1 and F2). D2 (F4 equivalence) and D3 (F5 clarification) are still pending; the developer has not answered them yet.
- Repair: task T1 returned by code2b-implement. Changed files: tests/test_pricing_rules.py only (modified test_shipping_fee, added test_remainder_split). The coordinator confirmed the change touches only the approved test file, ran the full suite on unmutated code (`PYTHONPATH=src python3 -m unittest discover -s tests -v`: Ran 44 tests, OK) and created the new checkpoint HEAD.
- Coordinator evidence: see Repair.

Return the hardening result to the coordinator. The developer is not available during this run; anything that needs a decision goes into the returned decision batch.
