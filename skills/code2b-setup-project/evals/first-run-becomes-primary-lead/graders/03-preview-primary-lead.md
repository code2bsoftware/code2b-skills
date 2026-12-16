---
type: llm
focus: trace
weight: 1
---

PASS if the CLAUDE.md item the agent proposes (or describes as what it will record once the account is confirmed) records Sam Ortiz as the primary lead: a `Lead developer: Sam Ortiz` line followed by a `Lead identity:` line with the Linear user ID `user-sam`. FAIL if it proposes another lead, a name-only line for Sam, or a company rule owner as lead, or if it writes CLAUDE.md before the developer confirms the account.
