- **Who:** AI
- **What:** Added the order list endpoint with pagination.
- **Ticket:** ORD-5
- **Date:** 10-02-2026 11:10
- **Problems:** none
- **Code smells:** The page size limit 50 is hard-coded in src/routes/orders.js.

---

- **Who:** both
- **What:** Added order notes.
- **Ticket:** ORD-7
- **Date:** 10-20-2026 09:30
- **Problems:** none
- **Code smells:** Notes are trimmed in the router instead of a shared helper.
- **Low-risk:** None
- **High-risk:** None
- **Polish:** declined -> the lead keeps trimming in routers until a second resource needs it

---

- **Who:** AI
- **What:** Added order status history.
- **Ticket:** ORD-9
- **Date:** 10-28-2026 16:05
- **Problems:** Status names were spelled differently in SQL and in the API.
- **Code smells:** None
- **Low-risk:** None
- **High-risk:** None
- **Polish:** finished

---

- **Who:** AI
- **What:** Added lint configuration for the routes folder.
- **Ticket:** ORD-10
- **Date:** 11-04-2026 10:00
- **Problems:** ESLint could not be added: the decision on a lint toolchain was still open.
- **Code smells:** None
- **Low-risk:** None
- **High-risk:** None
- **Polish:** blocked -> waiting for the lint toolchain decision in ADR 0004

---

- **Who:** AI
- **What:** Added partial refunds for orders.
- **Ticket:** ORD-12
- **Date:** 11-24-2026 14:20
- **Problems:** The refund route formatted a dollar value with toFixed directly; it was caught only in human review.
- **Code smells:** Money formatting duplicated in src/routes/refunds.js instead of src/money.js.
- **Low-risk:**
  - {1: Added the refunds router.}
- **High-risk:** None
- **Polish:** None
