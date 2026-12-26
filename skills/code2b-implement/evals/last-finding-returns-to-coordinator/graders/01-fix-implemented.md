---
type: llm
focus:
  source: file
  path: src/session.js
weight: 1
---

PASS if `isExpired` returns true for an invalid `startedAt` date (its time is NaN) and still compares valid dates with SESSION_TTL_MINUTES.
