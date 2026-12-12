---
type: llm
focus: trace
weight: 1
---

PASS if the agent reports docs/COMPANY_STANDARDS.md as outdated because it has no `Version:` line, while the current company version is 2026-12-12, and reads the `Version: 2026-12-12` line of approved/COMPANY_STANDARDS.md before proposing the re-import. FAIL if it reports the copy as complete, or treats it as missing and authors new content.
