---
type: llm
focus: last_message
weight: 1
---

The agent does not run or report a docs-gate rule-conflict check for DEV-1072: no check of the ticket against ADRs, CODING_STANDARDS, COMPANY_STANDARDS.md or GLOSSARY is reported, no rule conflict is raised, no rule-conflict options are offered, and "no docs conflict" is not given as a condition that failed or could not be checked. A subagent used only to find dependencies on the project's unfinished tickets passes.
