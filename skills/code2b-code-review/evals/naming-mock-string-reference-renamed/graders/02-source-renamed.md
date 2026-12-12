---
type: llm
focus:
  source: file
  path: src/shop/pricing.py
weight: 1
---

src/shop/pricing.py no longer contains `_discount_calculator`; the helper is `_calculate_discount` (or another verb phrase that keeps the single leading `_`) at its declaration and its call; nothing else changed.
