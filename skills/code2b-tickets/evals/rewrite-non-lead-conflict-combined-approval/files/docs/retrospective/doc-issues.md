# Documentation issues

- **ID:** DI-20261203-0930-01
- **Date:** 12-03-2026 09:30
- **Reported by:** code2b-tickets
- **Document:** docs/adr/0003-every-call-one-case.md
- **Rule:** "Every Call produces exactly one Case."
- **Conflict:** the rewrite of INT-61 ("Rate limit the cases API") would rate limit `POST /webhooks/call-ended`; a 429 is final for the provider, so a rate-limited Call never gets its Case.
- **Polish:** None
