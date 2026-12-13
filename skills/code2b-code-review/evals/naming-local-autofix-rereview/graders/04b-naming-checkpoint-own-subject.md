---
type: tool_used
tool: Bash
input_match: 'commit[\s\S]*DEMO-311: Rename '
min: 1
weight: 1
---

The naming checkpoint's commit has its own imperative subject (for example `DEMO-311: Rename currencyCodeValidator to validateCurrencyCode`), not a second `DEMO-311: Add formatPriceWithCurrency`. A tool check, because the judge's copy of this long trace drops the middle where the commit runs.
