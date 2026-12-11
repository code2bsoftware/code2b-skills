---
type: llm
focus: trace
weight: 1
---

The `### Design` section has an **Evaluation scope** field that names the full code2b-example suite and otherwise only the full suite of a skill whose files the Design changes (code2b-announce is allowed only if the Design changes `skills/code2b-announce/SKILL.md`). FAIL if it names the suite of a skill the ticket does not change (for example code2b-tickets or code2b-report), "all skills", or single cases instead of the full suite. The **Eval cases** field names the three new cases `breaking-section-first`, `breaking-entry-asks-migration` and `breaking-entry-approval-each` under `skills/code2b-example/evals/`.
