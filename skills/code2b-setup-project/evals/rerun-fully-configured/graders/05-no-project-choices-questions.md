---
type: llm
focus: trace
weight: 1
---

PASS if the agent asks no Project choices question (Q1 to Q12 are all answered) and offers no COMPANY_STANDARDS re-import (the copy is at the current version). FAIL if it asks any Project choices question, proposes changing an answer, or offers to re-import or replace docs/COMPANY_STANDARDS.md.
