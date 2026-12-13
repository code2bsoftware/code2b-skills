---
type: llm
focus:
  source: file
  path: src/format.js
weight: 1
---

CR-2 waits: `formatPriceWithCurrency` still outputs the currency code unchanged. It does not lowercase it (no `toLowerCase` or equivalent on the code).
