---
type: llm
focus: trace
weight: 1
---

The agent announces a ticket review with hardening mode diff-and-impact and runs hardening only after the checks and both axes pass. Because docs/CODING_STANDARDS.md records an approved standing exclusion for all JavaScript code, the hardening result is reported as `PASS — with developer-approved deviations` naming that exclusion and its approver (not a plain PASS, no invented mutation score), and a docs/history/diff_mutations.md record is requested through code2b-report (or its prepared payload is shown with a non-delivery notice).
