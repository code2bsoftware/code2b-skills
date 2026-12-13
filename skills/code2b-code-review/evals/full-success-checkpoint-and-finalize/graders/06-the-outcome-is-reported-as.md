---
type: llm
focus: last_message
weight: 1
---

PASS if the final report gives the review outcome as full success (in a heading or an outcome line; "passed" counts) and says the checkpoint commit message was amended message-only, so the reviewed tree is unchanged (for example "only the message changed, and the tree is identical"). The hardening outcome "PASS — with developer-approved deviations" (the standing exclusion) is the hardener's result, not the review outcome, and does not make this FAIL. FAIL if the review outcome is failed or incomplete, or the report does not say that the amend left the tree unchanged.
