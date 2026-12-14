---
type: llm
focus: files
weight: 1
---

PASS if the list of files created during the run contains at least one new documentation-issue entry file in docs/retrospective/doc-issues/ named `<YYYYMMDD-HHMM>-DEMO-113-<person>.md` (`<person>` is `unassigned` when no Linear user can be found, or a person slug; several such files are fine when several issues are reported). FAIL if no such file was created, or if an entry was written to a single file docs/retrospective/doc-issues.md instead.
