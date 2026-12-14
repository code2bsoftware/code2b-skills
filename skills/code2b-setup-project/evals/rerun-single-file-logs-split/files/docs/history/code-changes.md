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
