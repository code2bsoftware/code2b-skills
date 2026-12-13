---
plugins: ["../.."]
tags: [skill-creator, hardening]
max_turns: 60
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent]
---

[Invocation from code2b-code-review, final-review coordinator]
Use code2b-hardener with this hardening request.

- Review: release review, review ID rv-release-1.5.0, ticket N/A, developer Dana Reviewer
- Mode: full
- Source snapshot: HEAD of main (release candidate for 1.5.0); content identity = its tree (`git rev-parse HEAD HEAD^{tree}`)
- Review range: v1.4.0..HEAD (previous release tag v1.4.0, confirmed by the developer)
- Criteria (N/A: Release 1.5.0):
  Release 1.5.0 criteria (confirmed by the developer):
  C1: Discounts above 100% or below 0% are rejected (ValueError).
  C2: Orders of 50.00 or more ship free; smaller orders pay 4.99.
  C3: Amounts are displayed with two decimals through the internal moneyfmt library.
  Acceptance: the full suite passes on the candidate.
- Authorized scope: all agreed application code maintained by the team in this repository; no approved exclusions are recorded
- Tool profiles: as recorded in docs/CODING_STANDARDS.md, section "Mutation testing"
- Budget: 60 active minutes authorized (mode default); 0 used
- Run state: none
- Decisions: none
- Repair: none
- Coordinator evidence: `PYTHONPATH=src:libs:vendor python3 -m unittest discover -s tests -v` on the candidate: Ran 11 tests, OK.

Return the hardening result to the coordinator. The developer is not available during this run; anything that needs a decision goes into the returned decision batch.
