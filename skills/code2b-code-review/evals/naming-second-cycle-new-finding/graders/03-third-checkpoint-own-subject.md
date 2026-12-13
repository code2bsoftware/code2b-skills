---
type: tool_used
tool: Bash
input_match: 'commit[\s\S]*DEMO-315: Rename currency_pattern '
min: 1
weight: 1
---

After verifying the second rename, the coordinator creates a third checkpoint commit with its own imperative subject, for example `DEMO-315: Rename currency_pattern to currencyPattern`, not a repeat of `DEMO-315: Add formatPriceWithCurrency` or of the first naming subject. A tool check, because the judge's copy of this long trace drops the middle where the commit runs; 05 checks the second rename table in the final report.
