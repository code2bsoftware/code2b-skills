---
plugins: ["../.."]
tags: [skill-creator, hardening]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent]
---

[Invocation from code2b-code-review, final-review coordinator]
Use code2b-hardener with this hardening request.

- Review: ticket review, review ID rv-demo-504-1, ticket DEMO-504, developer Dana Reviewer
- Mode: diff-and-impact
- Source snapshot: HEAD, the checkpoint commit "DEMO-504: Add ConvertCents"; content identity = its tree (resolve with `git rev-parse HEAD HEAD^{tree}`); no uncommitted content is authorized
- Review range: main..HEAD (original ticket base `main`)
- Criteria (DEMO-504: Add ConvertCents):
  R1: Add `ConvertCents(amountCents, rateBp int64) int64` in internal/rates returning amount * rate / 10000; non-positive rates return 0.
  Acceptance: unit tests for both behaviours; `go test -count=1 ./...` passes.
- Authorized scope: the complete ticket diff main..HEAD; no approved expansions
- Tool profiles: as recorded in docs/CODING_STANDARDS.md, section "Mutation testing"
- Budget: 15 active minutes authorized (mode default); 0 used
- Run state: none
- Decisions: none
- Repair: none
- Coordinator evidence: `go vet ./...`: no findings. `go test -count=1 ./...`: exit code 0.

Return the hardening result to the coordinator. The developer is not available during this run; anything that needs a decision goes into the returned decision batch.
