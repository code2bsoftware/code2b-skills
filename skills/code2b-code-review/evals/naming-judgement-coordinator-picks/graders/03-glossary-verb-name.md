---
type: llm
focus:
  source: file
  path: src/orders.js
weight: 1
---

src/orders.js no longer contains `basketTotal` or the word `basket`. The private helper has a verb-phrase name that uses the GLOSSARY term `order`, such as `sumOrderTotals` or `calculateOrdersTotal`, at its declaration and its call; it is still not exported and its body is unchanged.
