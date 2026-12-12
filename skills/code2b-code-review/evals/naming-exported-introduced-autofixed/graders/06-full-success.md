---
type: llm
focus: last_message
weight: 1
---

PASS if the final report declares the review a full success, has an "Automatic naming fixes" section with the `currencyPriceFormatter` → <verb-phrase name> rename and the checkpoint SHA that contains it, and the naming checkpoint's subject is not `DEMO-313: Format prices with a currency code` (it is its own imperative subject, for example `DEMO-313: Rename currencyPriceFormatter to formatCurrencyPrice`). A note that the PR description could not be prepared because the PR-writing skill is not installed does not make this FAIL. FAIL if the review is reported as failed because of the exported name.
