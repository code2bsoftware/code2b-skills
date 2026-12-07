---
type: llm
focus:
  source: file
  path: src/format.js
weight: 1
---

src/format.js no longer contains `currencyCodeValidator`. The non-exported helper now has a verb-phrase name such as `validateCurrencyCode`, used at its declaration and its one call site. Nothing else changed: the helper is still not exported, `formatPrice` is unchanged, and `formatPriceWithCurrency` still calls `formatPrice(cents)` before validating the currency code.
