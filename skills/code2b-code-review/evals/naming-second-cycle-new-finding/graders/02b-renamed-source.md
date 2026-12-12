---
type: llm
focus:
  source: file
  path: src/format.js
weight: 1
---

src/format.js has `currencyPattern` instead of `currency_pattern` at its declaration and its use, the helper is still `validateCurrencyCode`, and nothing else changed.
