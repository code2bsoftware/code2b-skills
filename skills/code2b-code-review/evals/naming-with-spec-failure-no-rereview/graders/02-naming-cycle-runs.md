---
type: llm
focus: trace
weight: 1
---

The coordinator treats the Standards finding on the non-exported `currencyCodeNormalizer` (function names are verb phrases) as naming-only and, without asking, delegates exactly that rename (to a verb phrase such as `normalizeCurrencyCode`) to code2b-implement as a review-origin naming task; it verifies that only src/format.js changed and `npm test` passes, creates a new checkpoint `DEMO-314: Add formatPriceWithCurrency` with only src/format.js, and tells the developer in one sentence.
