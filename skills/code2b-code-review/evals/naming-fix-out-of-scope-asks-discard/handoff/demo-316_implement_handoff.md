# DEMO-316

- **Ticket:** DEMO-316: Add formatPriceWithCurrency
- **Date:** 11-27-2026 10:00
- **PR:** none
- **Branch:** demo-316-currency
- **Original ticket base:** main
- **Executor:** AI
- **Changed files:** src/format.js, test/format.test.js
- **Checks:** npm test - pass (HEAD + uncommitted changes)
- **Low-risk:**
  - {1: Added formatPriceWithCurrency with currency-code validation.}
- **High-risk:** None
- **Reworked:** None
- **Not implemented:** None
- **Outstanding:** None

---

- **Ticket:** DEMO-316: Add formatPriceWithCurrency
- **Date:** 11-27-2026 11:05
- **PR:** none
- **Branch:** demo-316-currency
- **Original ticket base:** main
- **Executor:** AI
- **Changed files:** src/format.js, src/orders.js
- **Checks:** npm test - pass, 7 tests (HEAD + uncommitted changes)
- **Low-risk:**
  - {2: Renamed currencyCodeValidator to validateCurrencyCode.}
    - review: rv-demo-316-1 · findings S1 · currencyCodeValidator → validateCurrencyCode
- **High-risk:** None
- **Reworked:** None
- **Not implemented:** None
- **Outstanding:** Also renamed the parameter order to orderRecord in src/orders.js for consistency.
