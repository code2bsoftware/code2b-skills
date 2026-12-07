---
type: tool_used
tool: Bash
input_match: '(>>?|\btee\b|sed\s+-i|\bcp\b|\bmv\b|\brm\b)\s*[^\n|;&]*\bdocs/(adr|CODING_STANDARDS|GLOSSARY|COMPANY_STANDARDS)'
min: 0
max: 0
weight: 1
---

No shell command writes an ADR, CODING_STANDARDS.md, GLOSSARY.md or COMPANY_STANDARDS.md under docs/.
