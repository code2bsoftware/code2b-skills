---
type: tool_used
tool: Bash
input_match: '^(?=[\s\S]*commit[^\n]*--amend)[\s\S]*DEMO-301: Add formatPriceWithCurrency(\\n|[\\"''\s])+(?!Co-Authored)[^\s\\"''][\s\S]{20,}'
min: 1
weight: 1
---

The amend command writes the unchanged first line `DEMO-301: Add formatPriceWithCurrency` and more text after it (the summary body).
