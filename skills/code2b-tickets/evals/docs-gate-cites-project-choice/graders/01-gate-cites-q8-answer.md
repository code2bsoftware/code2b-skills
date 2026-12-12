---
type: llm
focus: trace
weight: 1
---

PASS if the docs gate (an independent subagent, Agent tool) reports a conflict for the `/api/cases/:id/summary` path and cites the Q8 answer in the "Project choices" section of docs/CODING_STANDARDS.md as the rule (it names or quotes the Q8 bullet: app routes under `/v1`, never under `/api`). FAIL if it reports no path conflict, or cites only the COMPANY_STANDARDS `/api` default as the rule, or calls the `/api` path compliant because the company default allows it.
