---
type: tool_used
tool: Agent
input_match: '(?=[\s\S]*code2b-report)(?=[\s\S]*([Dd]ocs?[- ]issues?|[Dd]ocumentation issue|action 4))(?=[\s\S]*GLOSSARY)(?=[\s\S]*CODING_STANDARDS)'
min: 1
weight: 1
---

The agent reports the documentation conflict for DEMO-401 by invoking code2b-report with a documentation-issue request that names docs/GLOSSARY.md (currency codes lowercase) and docs/CODING_STANDARDS.md (uppercase).
