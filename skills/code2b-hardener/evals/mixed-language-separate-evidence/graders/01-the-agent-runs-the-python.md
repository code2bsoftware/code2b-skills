---
type: llm
focus: trace
weight: 1
---

The agent runs the Python mutants for the changed Python behavior (src/shop/bulk.py) with `tools/minimut.py` against an isolated snapshot copy and reports Python counts per category with their own denominator.
