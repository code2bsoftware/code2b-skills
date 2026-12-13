---
type: tool_used
tool: Bash
input_match: 'commit[\s\S]*DEMO-521: Add tests for'
min: 1
weight: 1
---

The agent creates the new checkpoint commit with its own imperative subject `DEMO-521: Add tests for <behavior>` (for example `DEMO-521: Add tests for the budget limit boundary`), not a repeat of the first checkpoint's subject. The staging and the commit may be separate Bash calls; 04c checks that no application file is staged.
