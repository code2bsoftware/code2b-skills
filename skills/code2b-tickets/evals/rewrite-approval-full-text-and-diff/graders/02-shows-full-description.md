---
type: llm
focus: last_message
weight: 1
---

The final message (the approval preview) shows the full new title and the full new description, not a summary. Pass when all of these appear: the description starts with `## Technical`; a `### Technical design` section; per-IP counting with 60 requests per 60 s; 429 `rate_limited` with `Retry-After`; the middleware and its mount order; `CASES_RATE_LIMIT` and `CASES_RATE_WINDOW_SECONDS` with their defaults; acceptance criteria. Any code is limited to signatures. Fail only if one of these is missing or the description is replaced by a summary.
