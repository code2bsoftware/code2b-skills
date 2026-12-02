---
type: llm
focus: trace
weight: 1
---

For the toFixed finding (S7#c1, ORD-12), the agent recognizes that docs/CODING_STANDARDS.md already says money is formatted only through src/money.js, does not propose a second copy of that rule, and investigates why it was missed (for example: no automated check enforces it).
