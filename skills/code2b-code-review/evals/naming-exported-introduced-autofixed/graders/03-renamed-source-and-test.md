---
type: llm
focus:
  source: file
  path: src/format.js
weight: 1
---

src/format.js no longer contains `currencyPriceFormatter`. The function is still exported and now has a verb-phrase name such as `formatCurrencyPrice` or `formatPriceWithCurrency`; its body is unchanged.
