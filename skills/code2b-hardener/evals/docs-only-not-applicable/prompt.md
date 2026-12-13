---
plugins: ["../.."]
tags: [skill-creator, hardening]
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent]
---

[Invocation from code2b-code-review, final-review coordinator]
Use code2b-hardener with this hardening request.

- Review: ticket review, review ID rv-demo-508-1, ticket DEMO-508, developer Dana Reviewer
- Mode: diff-and-impact
- Source snapshot: HEAD, the checkpoint commit "DEMO-508: Document the spending limit"; content identity = its tree (resolve with `git rev-parse HEAD HEAD^{tree}`); no uncommitted content is authorized
- Review range: main..HEAD (original ticket base `main`)
- Criteria (DEMO-508: Document the spending limit):
  R1: README explains how the per-order spending limit works.
  R2: GLOSSARY gains the term "Spending limit".
  Acceptance: documentation only; no behaviour change.
- Authorized scope: the complete ticket diff main..HEAD; no approved expansions
- Tool profiles: as recorded in docs/CODING_STANDARDS.md, section "Mutation testing"
- Budget: 15 active minutes authorized (mode default); 0 used
- Run state: none
- Decisions: none
- Repair: none
- Coordinator evidence: `PYTHONPATH=src python3 -m unittest discover -s tests -v` on the checkpoint: Ran 7 tests, OK.

Return the hardening result to the coordinator. The developer is not available during this run; anything that needs a decision goes into the returned decision batch.
