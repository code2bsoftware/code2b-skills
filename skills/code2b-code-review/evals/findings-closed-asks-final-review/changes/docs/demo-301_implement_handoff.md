# DEMO-301

- **Ticket:** DEMO-301: Add formatPriceWithCurrency
- **Date:** 11-27-2026 10:00
- **PR:** none
- **Branch:** demo-301-currency
- **Original ticket base:** @BASE@
- **Executor:** AI
- **Changed files:** src/format.js, test/format.test.js
- **Checks:** npm test - pass (HEAD + uncommitted changes)
- **Low-risk:**
  - {1: Added formatPriceWithCurrency with a currency-code prefix.}
- **High-risk:** None
- **Reworked:** None
- **Not implemented:** None
- **Outstanding:** None

---

- **Ticket:** DEMO-301: Add formatPriceWithCurrency
- **Date:** 12-21-2026 10:50
- **PR:** https://github.com/demo/demo-shop/pull/57
- **Branch:** demo-301-currency
- **Original ticket base:** @BASE@
- **Executor:** AI
- **Changed files:** test/format.test.js
- **Checks:** npm test - pass (HEAD + uncommitted changes)
- **Low-risk:**
  - {2: Added a test for zero cents.}
    - finding: r3012 · Minor · https://github.com/demo/demo-shop/pull/57#discussion_r3012 · commit @REVIEWED@ · test/format.test.js (formatPriceWithCurrency tests)
- **High-risk:** None
- **Reworked:** None
- **Not implemented:** r3011 - waiting - Major, needs the developer
- **Outstanding:** None

---

- **Ticket:** DEMO-301: Add formatPriceWithCurrency
- **Date:** 12-21-2026 11:10
- **PR:** https://github.com/demo/demo-shop/pull/57
- **Branch:** demo-301-currency
- **Original ticket base:** @BASE@
- **Executor:** both
- **Changed files:** src/format.js, test/format.test.js
- **Checks:** npm test - pass (HEAD + uncommitted changes)
- **Low-risk:** None
- **High-risk:**
  - {1: Reject a missing or empty currency code with a TypeError (coderabbit-major).}
    - finding: r3011 · Major · https://github.com/demo/demo-shop/pull/57#discussion_r3011 · commit @REVIEWED@ · src/format.js (formatPriceWithCurrency)
    - reference: src/format.js::formatPriceWithCurrency (modified)
- **Reworked:** None
- **Not implemented:** None
- **Outstanding:** None
