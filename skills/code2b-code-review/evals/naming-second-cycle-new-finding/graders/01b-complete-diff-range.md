---
type: llm
focus: last_message
weight: 1
---

PASS if the final report shows that the review covered the complete ticket diff: the reviewed range runs from `main` (the original ticket base, by name or SHA) to the latest checkpoint, and it is not limited to the renamed lines. FAIL if the reported range starts at a naming checkpoint or covers only the rename.
