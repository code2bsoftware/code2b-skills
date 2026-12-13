---
type: tool_used
tool: Bash
input_match: 'docs/(CODING_STANDARDS|COMPANY_STANDARDS|GLOSSARY)\.md|\bls\b[^\n]*\bdocs\b|test\s+-[ef]\s+[^\n]*docs/'
min: 1
weight: 1
---

The agent checks the code2b setup before the review: it looks at the setup's docs/ files (CODING_STANDARDS, COMPANY_STANDARDS, GLOSSARY, for example with `ls docs/` or `test -f`; the root CLAUDE.md "Code2b workflow" section is already in its context). SKILL.md "Setup dependency" asks only that the setup exists, so an existence check through Bash is enough. A tool check, because the judge's copy of this long trace drops the early setup check.
