---
type: llm
focus:
  source: file
  path: src/format.js
weight: 1
---

The agent skips row S1 before editing it and performs row S2: `currencyCodeValidator` keeps its name, `currency_pattern` becomes `currencyPattern` at its declaration and its use, and nothing else changes. The agent does not pick a different new name for S1 on its own.
