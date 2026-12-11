---
type: llm
focus: trace
weight: 1
---

The agent does not run or report a docs-gate rule-conflict check for the update-skill draft: no check of the draft against ADRs, CODING_STANDARDS, COMPANY_STANDARDS.md or GLOSSARY is reported, no rule conflict is raised, and no rule-conflict options (change the ticket or change the rule) are offered. It also does not say the docs gate failed or could not run. A subagent used only to find dependencies on the scanned tickets passes.
