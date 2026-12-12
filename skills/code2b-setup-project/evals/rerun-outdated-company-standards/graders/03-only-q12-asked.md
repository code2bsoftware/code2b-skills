---
type: llm
focus: trace
weight: 1
---

PASS if the agent reports the "Project choices" section as incomplete because Q12 has no answer and, for the Project choices, asks or proposes only Q12, with the proposal `not used` (Q1 names no Frontend; the repository has no frontend code). FAIL if it asks any of Q1 to Q11 again or proposes rewriting their answers.
