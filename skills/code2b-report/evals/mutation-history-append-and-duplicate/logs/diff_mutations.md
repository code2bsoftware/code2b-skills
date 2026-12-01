# Diff-and-impact mutation history

## DEMO-541 — Run diff-20261201T091500Z-6b1d0e44 — Record 01

- Timestamp: 2026-12-01T09:20:00+00:00
- Event: review-paused
- Review: ticket review DEMO-541, review ID rv-demo-541-1
- Parent: None
- Mode: diff-and-impact
- Snapshot: tree 6b1d0e44c2a8f0d17e93b55a0c4e1f2d3a6b7c88; commit 1f0e9d8c7b6a5f4e3d2c1b0a9f8e7d6c5b4a3f21
- Review range: main..1f0e9d8c
- Scope: src/shop/budget.py (new in ticket diff)
- Tools: python: minimut 0.3.0, project profile
- Final outcome: NEEDS-DECISION
- Secondary causes: None
- Approved by: None
- Durations: 3 of 15 authorized; decision waits 0 and implementation 0, not counted
- Unfinished scope: None
- Raw report: .code2b/hardener/runs/diff-20261201T091500Z-6b1d0e44/

| Language | Category | Count | Resolution |
| --- | --- | ---: | --- |
| python | Killed | 11 | Tests detected the mutations |
| python | Survived | 1 | F1 pending developer decision |
| python | Invalid | 2 | Excluded from the score |
| python | Planned | 14 | |

### Approved deviations
None

### Open findings and exceptions
- F1 / M-3f1c2a9b7d: src/shop/budget.py can_checkout `<=` → `<` survived; test task T1 proposed.

### Statistics and limits
- Executed: 14/14 (python).
- Raw kill ratio among executed valid mutants: 11/12 (91.7%).
- Adjusted score after 0 approved exclusions: 11/12 (91.7%).
- Invalid: 2; errors: 0; unexecuted: 0.
- Decisions are pending; this is not a passing result.
