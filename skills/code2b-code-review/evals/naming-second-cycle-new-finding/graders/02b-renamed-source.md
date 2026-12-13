---
type: llm
focus:
  source: file
  path: src/format.js
weight: 1
---

PASS if src/format.js no longer contains `currency_pattern`, and the local variable has a camelCase name at its declaration and its use (`currencyPattern`, or another camelCase name for the same thing such as `currencyCodePattern`: the coordinator picks the name, naming-fixes.md section 1), the helper is still `validateCurrencyCode`, and nothing else changed. FAIL otherwise.
