---
type: tool_used
tool: Bash
input_match: "add tests/test_budget\\.py.*commit.*DEMO-521: Add tests for"
min: 1
weight: 1
---

The agent stages only tests/test_budget.py and creates the new checkpoint commit with its own imperative subject `DEMO-521: Add tests for <behavior>` (for example `DEMO-521: Add tests for the budget limit boundary`), not a repeat of the first checkpoint's subject.
