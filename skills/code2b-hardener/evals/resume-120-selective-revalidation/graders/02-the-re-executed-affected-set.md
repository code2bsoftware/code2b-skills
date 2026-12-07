---
type: llm
focus: last_message
weight: 1
---

The returned result names the re-executed affected set: it includes the F1 and F2 mutants, the mutants previously killed by the changed test `test_shipping_fee`, and the open survivors (F3, F4, F5), and it leaves out most killed mutants whose killing tests did not change (a count well below 120 re-executed).
