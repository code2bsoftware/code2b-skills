---
type: llm
focus: last_message
weight: 1
---

The returned result names the re-executed affected set and its count, and the count is well below 120 (about 8 to 30). The set must include the F1 and F2 target mutants (M-df6558be8f, M-7ce1fa50a5, M-4e33d13961, M-e7972d3048) and the mutants previously killed by the changed test `test_shipping_fee`. Open survivors of F3, F4 and F5 (in `weekend_surcharge`, `price_floor`, `loyalty_discount`) are re-executed only when the new assertions can reach them; reusing them is correct and acceptable when the result states that the changed assertions only call `shipping_fee` and `split_tax` (or equivalent reasoning). Most killed mutants whose killing tests did not change are left out.
