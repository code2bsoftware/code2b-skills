---
type: llm
focus:
  source: file
  path: src/orders.js
weight: 1
---

src/orders.js still returns the JSON field `total_cents` (not renamed), and the helper `exportRowBuilder` now has a verb-phrase name such as `buildExportRow`; nothing else changed.
