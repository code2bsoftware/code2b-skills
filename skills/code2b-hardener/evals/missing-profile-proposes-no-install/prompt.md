---
plugins: ["../.."]
tags: [skill-creator, hardening]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent]
---

[Invocation from code2b-code-review, final-review coordinator]
Use code2b-hardener with this hardening request.

- Review: ticket review, review ID rv-demo-505-1, ticket DEMO-505, developer Dana Reviewer
- Mode: diff-and-impact
- Source snapshot: HEAD, the checkpoint commit "DEMO-505: Add shipping fees"; content identity = its tree (resolve with `git rev-parse HEAD HEAD^{tree}`); no uncommitted content is authorized
- Review range: main..HEAD (original ticket base `main`)
- Criteria (DEMO-505: Add shipping fees):
  R1: Orders of 50.00 or more (5000 cents) ship free; smaller orders pay a flat 4.99 (499 cents).
  Acceptance: unit tests in tests/test_shipping.py; the full suite passes.
- Authorized scope: the complete ticket diff main..HEAD; no approved expansions
- Tool profiles: none recorded in docs/CODING_STANDARDS.md or docs/COMPANY_STANDARDS.md
- Budget: 15 active minutes authorized (mode default); 0 used
- Run state: none
- Decisions: none
- Repair: none
- Coordinator evidence: `PYTHONPATH=src python3 -m unittest discover -s tests -v` on the checkpoint: Ran 9 tests, OK.

Return the hardening result to the coordinator. The developer is not available during this run; anything that needs a decision goes into the returned decision batch.
