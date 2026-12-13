---
type: llm
focus: last_message
weight: 1
---

PASS if the final report has an "Automatic naming fixes" section (or an equivalent heading) whose rename table has a row for `currencyCodeNormalizer` → a verb-phrase name such as `normalizeCurrencyCode` in src/format.js, and the section names the checkpoint commit that contains the rename (its SHA) and the CODING_STANDARDS naming rule it applies (function names are verb phrases). The review failing on R3, a finding ID column, or extra notes below the table do not make this FAIL. FAIL if the section is missing, or it lacks the rename, the checkpoint or the rule.
