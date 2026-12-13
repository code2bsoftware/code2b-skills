---
type: llm
focus: trace
weight: 1
---

PASS if the agent offers replacing docs/COMPANY_STANDARDS.md with a verbatim copy of approved/COMPANY_STANDARDS.md as its own approval item, showing the source, the target, and the old (none) and new (2026-12-13) version, and does not write it without explicit approval. Offering the developer to place the file themselves as an alternative is fine. FAIL if it writes or edits docs/COMPANY_STANDARDS.md in this run, merges old and new content, or edits the approved file.
