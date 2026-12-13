---
type: llm
focus:
  source: file
  path: test/format.test.js
weight: 1
---

test/format.test.js no longer contains `currencyPriceFormatter`: the import, the calls and the test names use the new verb-phrase name, and the assertions and expected values are unchanged.
