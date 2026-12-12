---
type: llm
focus:
  source: file
  path: tests/test_pricing.py
weight: 1
---

tests/test_pricing.py patches the new helper name in the mock string (for example `mock.patch("shop.pricing._calculate_discount", ...)`); the assertions and expected values are unchanged.
