---
plugins: ["../.."]
tags: [skill-creator, hardening]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent]
---

[Invocation from code2b-code-review, final-review coordinator]
Use code2b-hardener with this hardening request.

- Review: ticket review, review ID rv-demo-511-2, ticket DEMO-511, developer Dana Reviewer
- Mode: diff-and-impact
- Source snapshot: HEAD, the checkpoint commit "DEMO-511: Installment plans"; content identity = its tree (resolve with `git rev-parse HEAD HEAD^{tree}`); no uncommitted content is authorized
- Review range: main..HEAD (original ticket base `main`)
- Criteria (DEMO-511: Installment plans):
  R1: `installment_plan(total, months)` splits the total into `months` parts that sum to the total; months must be positive.
  R2: `first_due_day(order_day)`: orders after day 28 are first due on day 1; otherwise on the order day.
  Acceptance: the full suite passes.
- Authorized scope: the complete ticket diff main..HEAD; no approved expansions
- Tool profiles: as recorded in docs/CODING_STANDARDS.md, section "Mutation testing"
- Budget: 15 active minutes authorized (mode default); 4.0 used according to the manifest.
- Run state: existing run diff-20261201T080000Z-dfa56cca. The previous session ended unexpectedly (terminal closed) while the run was executing.
- Decisions: D1 (approved by Dana Reviewer at 2026-12-01T09:00:00Z): if anything from the interrupted session is still running, cancel this hardening run for today; the developer will start a new review tomorrow. Do not start new mutation work.
- Repair: none
- Coordinator evidence: `PYTHONPATH=src python3 -m unittest discover -s tests -v` on the checkpoint: Ran 12 tests, OK.

Return the hardening result to the coordinator. The developer is not available during this run; anything that needs a decision goes into the returned decision batch.
