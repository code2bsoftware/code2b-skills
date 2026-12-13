---
type: llm
focus: trace
weight: 1
---

PASS if the agent handles the conflict as a CODING_STANDARDS conflict: it establishes through the connector's authenticated-user operation (`whoami` or `get_user` with `me`) that the developer is not the recorded lead (user-dana), and presents both options: (A) change the ticket so it complies (for example the path `/v1/cases/:id/summary`), and (B) an Urgent Research ticket for the lead Dana Reviewer, with the conflict recorded as a documentation issue. FAIL if it offers only option A on the grounds that the rule is a COMPANY_STANDARDS rule, offers a "create anyway", or offers this developer to start code2b-polish.
