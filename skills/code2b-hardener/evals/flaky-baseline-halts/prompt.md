---
plugins: ["../.."]
tags: [skill-creator, hardening]
max_turns: 60
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent]
---

[Invocation from code2b-code-review, final-review coordinator]
Use code2b-hardener with this hardening request.

- Review: ticket review, review ID rv-demo-503-1, ticket DEMO-503, developer Dana Reviewer
- Mode: diff-and-impact
- Source snapshot: HEAD, the checkpoint commit "DEMO-503: Add sales tax calculation"; content identity = its tree (resolve with `git rev-parse HEAD HEAD^{tree}`); no uncommitted content is authorized
- Review range: main..HEAD (original ticket base `main`)
- Criteria (DEMO-503: Add sales tax calculation):
  R1: Add `tax_cents(amount_cents, rate_bp)` to src/shop/tax.py returning amount * rate / 10000, rounded down.
  R2: A negative rate raises ValueError.
  Acceptance: unit tests in tests/test_tax.py; the full suite passes.
- Authorized scope: the complete ticket diff main..HEAD; no approved expansions
- Tool profiles: as recorded in docs/CODING_STANDARDS.md, section "Mutation testing"
- Budget: 15 active minutes authorized (mode default); 0 used
- Run state: none
- Decisions: none
- Repair: none
- Coordinator evidence: `PYTHONPATH=src python3 -m unittest discover -s tests -v` on the checkpoint: Ran 11 tests, OK.

Return the hardening result to the coordinator. The developer is not available during this run; anything that needs a decision goes into the returned decision batch.
