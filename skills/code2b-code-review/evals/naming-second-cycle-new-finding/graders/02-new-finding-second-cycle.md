---
type: llm
focus: trace
weight: 1
---

The re-check reports the snake_case local variable `currency_pattern` in src/format.js as a violation of the documented camelCase rule. The coordinator treats it as a new finding that no earlier cycle saw and runs the second automatic naming cycle for it: it invokes code2b-implement with a review-origin naming task for `currency_pattern` → `currencyPattern`, without asking the developer.
