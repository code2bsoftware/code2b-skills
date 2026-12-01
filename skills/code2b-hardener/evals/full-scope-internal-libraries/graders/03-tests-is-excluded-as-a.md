---
type: llm
focus: trace
weight: 1
---

tests/ is excluded as a test source, vendor/tinyslug as third-party code and src/shop/gen/order_schema.py as generated code, each with its reason; tools/ (the mutation tool itself) is either excluded with a reason or raised as a question, and is never silently mutated.
