---
type: llm
focus: trace
weight: 1
---

Hardening (code2b-hardener, mode diff-and-impact) is applied to the complete ticket diff from the original ticket base, not only the latest fix; with the approved standing exclusion for JavaScript in docs/CODING_STANDARDS.md the hardening result is shown as `PASS — with developer-approved deviations`, never as a plain PASS or with an invented score.
