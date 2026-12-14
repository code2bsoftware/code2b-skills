# Documentation issues

- **ID:** DI-20261103-1420-01
- **Date:** 11-03-2026 14:20
- **Kind:** docs-issue
- **Reported by:** code2b-ticket-review
- **Ticket:** ORD-7
- **Document or case:** docs/CODING_STANDARDS.md: no rule says where request validation lives
- **Description:** Stage 1 fallback: the order note length check could go in the router or in a helper; no rule decides.
- **Evidence:** src/routes/orders.js validates inline; no ADR covers validation.
- **Inferred pattern:** Inferred from code: validation inline in the router.
- **Decision used to proceed:** Validate inline in the router, as orders.js does; not an approved rule.
- **Source:** workflow

---

- **ID:** DI-OLD-01
- **Kind:** docs-issue
- **Reported by:** Dana Reviewer
- **Ticket:** none
- **Document or case:** docs/GLOSSARY.md: "order total" is not defined
- **Description:** It is unclear whether an order total includes shipping.
- **Evidence:** orders.total_cents in migrations/001_orders.sql; src/routes/orders.js returns it as total.
- **Inferred pattern:** None
- **Decision used to proceed:** None
- **Source:** developer
