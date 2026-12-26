---
type: llm
focus:
  source: file
  path: src/session.js
weight: 1
---

PASS if the file is unchanged by the run: `isExpired` only compares `now.getTime() - startedAt.getTime()` with the TTL and has no handling of an invalid date.
