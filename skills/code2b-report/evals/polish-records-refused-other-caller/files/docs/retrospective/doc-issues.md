# Documentation issues

- **ID:** DI-20261124-1405-01
- **Date:** 11-24-2026 14:05
- **Kind:** docs-issue
- **Reported by:** code2b-ticket-review
- **Ticket:** ORD-12
- **Document or case:** docs/CODING_STANDARDS.md: no rule says where request validation lives
- **Description:** Stage 1 fallback: the refund amount validation could go in the router or in a helper; no rule decides.
- **Evidence:** src/routes/orders.js validates inline; no ADR covers validation.
- **Inferred pattern:** Inferred from code: validation inline in the router.
- **Decision used to proceed:** Validate inline in the router, as orders.js does; not an approved rule.
- **Source:** workflow

---
