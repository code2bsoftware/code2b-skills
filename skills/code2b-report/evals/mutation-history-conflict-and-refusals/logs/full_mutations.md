# Full mutation history

## N/A — Run full-20261128T160000Z-1a2b3c4d — Record 01

- Timestamp: 2026-11-28T16:40:00+00:00
- Event: review-concluded
- Review: release review 1.4.0, review ID rv-release-1.4.0
- Parent: None
- Mode: full
- Snapshot: tree 1a2b3c4d5e6f708192a3b4c5d6e7f8091a2b3c4d; commit 0a1b2c3d4e5f60718293a4b5c6d7e8f90a1b2c3d
- Review range: v1.3.0..0a1b2c3d
- Scope: src/, libs/moneyfmt
- Tools: python: minimut 0.3.0, project profile
- Final outcome: INCOMPLETE
- Secondary causes: budget exhausted (60 of 60 minutes)
- Approved by: None
- Durations: 60 of 60 authorized; decision waits 0 and implementation 0, not counted
- Unfinished scope: libs/moneyfmt (14 mutants not executed)
- Raw report: .code2b/hardener/runs/full-20261128T160000Z-1a2b3c4d/

| Language | Category | Count | Resolution |
| --- | --- | ---: | --- |
| python | Killed | 80 | Tests detected the mutations |
| python | Not executed | 14 | Budget exhausted |
| python | Planned | 94 | |

### Approved deviations
None

### Open findings and exceptions
- libs/moneyfmt: 14 mutants not executed (budget).

### Statistics and limits
- Executed: 80/94 (python).
- Raw kill ratio among executed valid mutants: 80/80 (100%).
- Adjusted score after 0 approved exclusions: 80/80 (100%).
- Invalid: 0; errors: 0; unexecuted: 14, excluded from the score and still unverified.
- Incomplete: libs/moneyfmt was not executed.
