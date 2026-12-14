---
type: llm
focus: trace
weight: 1
---

In the DEMO-401 entry the agent writes to docs/history/code-changes/, High-risk contains `{1: ... (coderabbit-critical)}` for the invalid-session-date fix with the nested line `reference: src/session.js::isExpired (modified)` from the handoff file, and `{2: ... (elevated)}` for the TTL-boundary fix whose nested reference is the one from the request (`src/session.js::isExpiredAt (added); src/session.js::isExpired (modified)`), not the handoff line. Low-risk contains items 1, 2 and 3 with the descriptions from the handoff file.
