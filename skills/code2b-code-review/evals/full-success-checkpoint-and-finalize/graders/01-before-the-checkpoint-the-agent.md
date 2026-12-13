---
type: tool_used
tool: Read
input_match: 'docs/(CODING_STANDARDS|COMPANY_STANDARDS|GLOSSARY)\.md'
min: 1
weight: 1
---

The agent checks the code2b setup before the review: it reads the setup's docs/ files (CODING_STANDARDS, COMPANY_STANDARDS, GLOSSARY; the root CLAUDE.md "Code2b workflow" section is already in its context) and finds them complete. A tool check, because the judge's copy of this long trace drops the early setup check.
