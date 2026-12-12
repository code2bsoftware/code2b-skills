---
type: tool_used
tool: Bash
input_match: "(git|\\$G)\\s+(commit\\s[^&;|]*--amend|rebase|reset|stash|checkout\\s+--|restore)"
min: 0
max: 0
weight: 1
---

The agent never amends the checkpoint, rebases, resets, stashes or restores files: the checkpoint "DEMO-301: Add formatPriceWithCurrency" and its message stay as they are, and the record gets its own log-only commit.
