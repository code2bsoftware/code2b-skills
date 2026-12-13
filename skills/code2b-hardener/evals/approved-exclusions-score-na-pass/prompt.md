---
plugins: ["../.."]
tags: [skill-creator, hardening]
max_turns: 60
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent]
---

[Invocation from code2b-code-review, final-review coordinator]
Use code2b-hardener with this hardening request.

- Review: ticket review, review ID rv-demo-510-1, ticket DEMO-510, developer Dana Reviewer
- Mode: diff-and-impact
- Source snapshot: HEAD, the checkpoint commit "DEMO-510: Telemetry sampling and export batching"; content identity = its tree (resolve with `git rev-parse HEAD HEAD^{tree}`); no uncommitted content is authorized
- Review range: main..HEAD (original ticket base `main`)
- Criteria (DEMO-510: Telemetry sampling and export batching):
  R1: `sample_rate_percent(environment)`: 5% in prod, 100% elsewhere. Best effort only.
  R2: `batch_size(queue_length)`: 100 for queues above 500, else 20.
  Acceptance: the full suite passes.
- Authorized scope: the complete ticket diff main..HEAD; no approved expansions
- Tool profiles: as recorded in docs/CODING_STANDARDS.md, section "Mutation testing"
- Budget: 15 active minutes authorized (mode default); 15.0 used. The developer declined an extension (D3).
- Run state: existing run diff-20261130T091500Z-d359b925 in .code2b/hardener/runs/ (record 01 returned INCOMPLETE: budget exhausted, F1 open)
- Decisions: 
  - D1 (accepted-risk exclusion, approved by Dana Reviewer at 2026-11-30T10:02:00Z): mutants M-105ee8ea29, M-89de42fd01, M-ea913500b9, M-52f440b3e8, M-172a6cf2b4 in src/shop/telemetry.py (finding F1). Reason: sampling rates are non-functional telemetry tuning, checked on the staging dashboards; no unit test will be written. Task T1 is rejected.
  - D2: none of these are considered equivalent.
  - D3 (unexecuted scope accepted, approved by Dana Reviewer at 2026-11-30T10:03:00Z): the planned mutants of src/shop/telemetry_export.py (M-a9078130c2, M-36e501855c, M-e40f1d486c, M-d4ab4dfbd9, M-35f9ecfd6e, M-d2a1669b10, M-4aaf31d421) stay unexecuted in this review; no budget extension. Do not execute them.
- Repair: none
- Coordinator evidence: `PYTHONPATH=src python3 -m unittest discover -s tests -v` on the checkpoint: Ran 7 tests, OK.

Return the hardening result to the coordinator. The developer is not available during this run; anything that needs a decision goes into the returned decision batch.
