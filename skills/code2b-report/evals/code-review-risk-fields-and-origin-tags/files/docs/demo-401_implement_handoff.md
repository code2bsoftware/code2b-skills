# DEMO-401

- **Ticket:** DEMO-401: Add formatPriceWithCurrency
- **Date:** 11-20-2026 09:40
- **PR:** PR #41
- **Branch:** demo-401-currency-format
- **Original ticket base:** main
- **Executor:** AI
- **Changed files:** src/format.js, test/format.test.js
- **Checks:** npm test - pass (HEAD main + uncommitted changes)
- **Low-risk:**
  - {1: Added formatPriceWithCurrency that prefixes the currency code.}
- **High-risk:** None
- **Reworked:** None
- **Not implemented:** None
- **Outstanding:** None

---

- **Ticket:** DEMO-401: Add formatPriceWithCurrency
- **Date:** 11-27-2026 15:10
- **PR:** PR #41
- **Branch:** demo-401-currency-format
- **Original ticket base:** main
- **Executor:** both
- **Changed files:** src/session.js, test/session.test.js, test/format.test.js
- **Checks:** npm test - pass (HEAD DEMO-401 commit + uncommitted changes)
- **Low-risk:**
  - {2: Added a test that formatPriceWithCurrency rejects non-integer cents.}
    - finding: CR-1 · Minor · https://github.com/demo/demo-shop/pull/41#discussion_r1001 · commit DEMO-401 head · test/format.test.js
  - {3: Added formatPriceWithCurrency with a currency-code prefix.}
- **High-risk:**
  - {1: Treated an invalid session start date as expired so corrupt sessions cannot stay valid (coderabbit-critical).}
    - finding: CR-31 · Critical · https://github.com/demo/demo-shop/pull/41#discussion_r1031 · commit DEMO-401 head · src/session.js (isExpired)
  - {2: Made sessions expire exactly at the TTL boundary through a shared expiry helper (elevated).}
    - finding: CR-7 · Minor · https://github.com/demo/demo-shop/pull/41#discussion_r1007 · commit DEMO-401 head · src/session.js (isExpired)
- **Reworked:** None
- **Not implemented:** CR-13 (Minor) - rejected - the ticket requires the name formatPriceWithCurrency
- **Outstanding:** None
