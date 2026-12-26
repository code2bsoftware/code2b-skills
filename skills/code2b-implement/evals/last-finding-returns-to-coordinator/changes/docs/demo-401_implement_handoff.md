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
  - {1: Added formatPriceWithCurrency with a currency-code prefix.}
- **High-risk:** None
- **Reworked:** None
- **Not implemented:** None
- **Outstanding:** None

---

- **Ticket:** DEMO-401: Add formatPriceWithCurrency
- **Date:** 11-20-2026 11:15
- **PR:** PR #41
- **Branch:** demo-401-currency-format
- **Original ticket base:** main
- **Executor:** AI
- **Changed files:** test/format.test.js
- **Checks:** npm test - pass (PR head + uncommitted changes)
- **Low-risk:**
  - {2: Added a test that formatPriceWithCurrency rejects non-integer cents.}
    - finding: CR-1 · Minor · https://github.com/demo/demo-shop/pull/41#discussion_r1001 · commit PR head · test/format.test.js (formatPriceWithCurrency tests)
- **High-risk:** None
- **Reworked:** None
- **Not implemented:** CR-22 - waiting - coderabbit-major, needs the developer
- **Outstanding:** CR-22
