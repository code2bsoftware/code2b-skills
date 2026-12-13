---
type: llm
focus: last_message
weight: 1
---

PASS if the final report's "Automatic naming fixes" section (or an equivalent heading) shows the rename table with the columns Kind, File, Old name and New name (a Finding column may be added) and a row of kind `exported function` for `currencyPriceFormatter` → <verb-phrase name>, under a heading line that names the checkpoint SHA containing the rename and the cited naming rule. FAIL if the kind is not `exported function`, or the columns, the checkpoint or the rule are missing.

(The notice that sends this table before the re-check is required by references/naming-fixes.md flow step 6, but it falls in the middle of a long trace that the judge's copy elides, so this grader checks the table in the final report.)
