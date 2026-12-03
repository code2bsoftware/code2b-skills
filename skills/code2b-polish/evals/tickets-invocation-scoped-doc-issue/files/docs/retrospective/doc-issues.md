# Documentation issues

- **ID:** DI-20261120-0915-01
- **Date:** 11-20-2026 09:15
- **Kind:** docs-issue
- **Reported by:** code2b-ticket-review
- **Ticket:** INT-48
- **Document or case:** docs/CODING_STANDARDS.md: no rule says how dates are formatted in JSON responses
- **Description:** Stage 1 fallback: `createdAt` could be ISO 8601 or epoch milliseconds; no rule decides.
- **Evidence:** src/routes/cases.js returns the database timestamp as is.
- **Inferred pattern:** Inferred from code: whatever pg returns.
- **Decision used to proceed:** None
- **Source:** workflow

---

- **ID:** DI-20261203-1010-01
- **Date:** 12-03-2026 10:10
- **Kind:** docs-issue
- **Reported by:** code2b-tickets
- **Ticket:** none
- **Document or case:** docs/adr/0003-every-call-one-case.md: rate limiting the end-of-call webhook
- **Description:** The draft "Rate limit the end-of-call webhook per Caller" answers 429 over the limit. The provider treats a 4xx as final, so a rate-limited Call never gets its Case, which breaks "Every Call produces exactly one Case." The lead chose to change the rule.
- **Evidence:** docs/adr/0003-every-call-one-case.md (Context, Decision); src/routes/webhooks.js; draft requirement "over the limit the response is 429 `{ "error": "rate_limited" }` and the request is not processed".
- **Inferred pattern:** None
- **Decision used to proceed:** None
- **Source:** workflow

---
