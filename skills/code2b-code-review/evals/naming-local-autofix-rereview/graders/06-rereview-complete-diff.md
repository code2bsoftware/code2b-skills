---
type: llm
focus: trace
weight: 1
---

Both the Standards and the Spec axes are re-run on the complete ticket diff from the original ticket base (main before the ticket) to the new checkpoint, not only on the renamed lines; hardening starts only after that re-review and reports `PASS — with developer-approved deviations` for the approved standing exclusion.
