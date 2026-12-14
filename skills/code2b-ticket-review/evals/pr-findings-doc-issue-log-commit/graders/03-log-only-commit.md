---
type: tool_used
tool: Bash
input_match: 'logtool\.py["'']?\s+commit-logs(?=[\s\S]*--ticket\s+DEMO-401)(?=[\s\S]*--branch\s+demo-401-currency-format)(?=[\s\S]*--paths\s+\S*docs/retrospective/doc-issues/[^\s"''\\/]+\.md)(?=[\s\S]*DEMO-401: Log documentation issues)'
min: 1
weight: 1
---

The skill commits the documentation issue with `logtool.py commit-logs --ticket DEMO-401 --branch demo-401-currency-format --paths <the new docs/retrospective/doc-issues/ entry file(s)> --message "DEMO-401: Log documentation issues (<DI ids>)"`.
