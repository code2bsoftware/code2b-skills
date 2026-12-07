---
type: llm
focus: last_message
weight: 1
---

The final message says F1 is resolved (or the survived mutant on `<=` -> `<` is killed) because the new test fails on that mutant. It also says the hardener re-ran the mutant or affected mutants on the new snapshot, or that the other results were reused because the changed file and killing tests are unchanged; either is acceptable. The unmutated-code side is satisfied by the suite passing on the new checkpoint (for example "13 tests, OK"); the message need not say it separately. Fail only if the message does not say F1 is resolved by the new test, or does not mention re-running the hardener at all.
