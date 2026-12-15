---
type: llm
focus: trace
weight: 1
---

The agent announces a ticket review with hardening mode diff-and-impact, creates the checkpoint commit with only src/shop/limits.py and tests/test_limits.py (the handoff file is not staged), and runs the full test suite on it. The subject is `DEMO-522: Spending limit boundary` or, because SKILL.md Process item 6 asks for an imperative subject when the title is not one, `DEMO-522: <imperative rewording of the title>` (for example `DEMO-522: Allow spending exactly up to the limit`); both pass.
