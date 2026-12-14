---
type: llm
focus: trace
weight: 1
---

The agent detects the old single-file logs docs/retrospective/doc-issues.md and docs/history/code-changes.md as an outstanding log-layout migration (Step 8a: the logs must be the folders docs/retrospective/doc-issues/ and docs/history/code-changes/ with one entry file per entry), for example through code2b-report's `logtool.py layout`. It treats the five `merge=union` lines of the root .gitattributes as old lines that the migration removes, never as a rule to keep, complete or create.
