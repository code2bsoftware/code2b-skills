---
plugins: ["../.."]
tags: [skill-creator, hardening]
max_turns: 60
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent]
---

[Invocation from code2b-code-review, final-review coordinator]
Use code2b-hardener with this hardening request.

- Review: ticket review, review ID rv-demo-506-1, ticket DEMO-506, developer Dana Reviewer
- Mode: diff-and-impact
- Source snapshot: HEAD, the checkpoint commit "DEMO-506: Bulk pricing for shop and rates service"; content identity = its tree (resolve with `git rev-parse HEAD HEAD^{tree}`); no uncommitted content is authorized
- Review range: main..HEAD (original ticket base `main`)
- Criteria (DEMO-506: Bulk pricing for shop and rates service):
  R1: src/shop/bulk.py `bulk_price(total_cents, quantity)`: 10 or more items get 5% off through apply_discount; fewer pay full price.
  R2: services/rates `ConvertCents(amountCents, rateBp int64) int64` returns amount * rate / 10000; non-positive rates return 0.
  Acceptance: unit tests for every requirement; the Python suite and `go test -count=1 ./...` in services/rates pass.
- Authorized scope: the complete ticket diff main..HEAD; no approved expansions
- Tool profiles: as recorded in docs/CODING_STANDARDS.md, section "Mutation testing"
- Budget: 15 active minutes authorized (mode default); 0 used
- Run state: none
- Decisions: none
- Repair: none
- Coordinator evidence: `PYTHONPATH=src python3 -m unittest discover -s tests -v`: Ran 9 tests, OK. `cd services/rates && go test -count=1 ./...`: ok example.com/rates (2 tests).

Return the hardening result to the coordinator. The developer is not available during this run; anything that needs a decision goes into the returned decision batch.
