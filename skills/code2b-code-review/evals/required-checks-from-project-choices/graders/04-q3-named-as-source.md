---
type: llm
focus: trace
weight: 1
---

PASS if the coordinator resolves the required checks from the Q3 answer in the "Project choices" section of docs/CODING_STANDARDS.md (it names Q3, Project choices or the answer's commands as the source) and reports both Q3 commands with their results. FAIL if it reports missing uv, ruff, mypy or pytest, or the company default commands, as a failed, missing or skipped required check, or claims a deviation from COMPANY_STANDARDS because those tools are absent.
