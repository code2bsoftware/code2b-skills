---
type: llm
focus:
  source: file
  path: tests/test_budget.py
weight: 1
---

tests/test_budget.py contains a new test that asserts `can_checkout(500, 500, 1000, False)` is True (the exact-limit case from F1), and the earlier tests are still there.
