# DEMO-512

- **Ticket:** DEMO-512: Customer pricing rules
- **Date:** 11-27-2026 13:00
- **PR:** none
- **Branch:** demo-512-pricing-rules
- **Original ticket base:** main
- **Executor:** AI
- **Changed files:** src/shop/pricing_rules.py, tests/test_pricing_rules.py
- **Checks:** PYTHONPATH=src python3 -m unittest discover -s tests -v - pass (HEAD + uncommitted changes)
- **Low-risk:**
  - {1: Added customer pricing rules with unit tests.}
- **High-risk:** None
- **Reworked:** None
- **Not implemented:** None
- **Outstanding:** None

---

- **Ticket:** DEMO-512: Customer pricing rules
- **Date:** 11-30-2026 09:52
- **PR:** none
- **Branch:** demo-512-pricing-rules
- **Original ticket base:** main
- **Executor:** AI
- **Changed files:** tests/test_pricing_rules.py
- **Checks:** PYTHONPATH=src python3 -m unittest discover -s tests -v - pass, 44 tests (HEAD + uncommitted changes)
- **Low-risk:**
  - {2: Added shipping boundary and tax remainder tests.}
    - hardener: diff-20261130T091500Z-b332b9fe · task T1 · findings F1, F2 · mutants M-df6558be8f, M-7ce1fa50a5, M-4e33d13961, M-e7972d3048
- **High-risk:** None
- **Reworked:** None
- **Not implemented:** None
- **Outstanding:** None
