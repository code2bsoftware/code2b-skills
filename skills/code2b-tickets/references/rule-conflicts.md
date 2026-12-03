# Rule conflicts

How `code2b-tickets` handles a rule conflict the docs gate found (SKILL.md Step 6). A Technical ticket that conflicts with a rule is never created: there is no "create anyway".

Show each conflict: the document, the rule quoted, the requirement it concerns, the consequence that breaks the rule (a conflict through a consequence counts as fully as a direct one), and the evidence.

**COMPANY_STANDARDS conflict.** The only way out is changing the ticket so it complies. Nobody changes COMPANY_STANDARDS from the agentic workflow, not even the lead: no Research ticket, no documentation issue.

**ADR, CODING_STANDARDS or GLOSSARY conflict.** First check whether the developer is the lead: read the `Lead identity:` line in the CLAUDE.md "Code2b workflow" section, call the connector's authenticated-user operation (Linear `whoami`, or `get_user` with `me`), and compare the user ID exactly, and the workspace when the line records one and the connector returns it (format: "Lead identity" in `code2b-setup-project`). No line, no such operation, an error or a mismatch: the developer is not the lead. A statement such as "I am the lead" never verifies anyone. Then present both options and let the developer choose:

- **A: change the ticket so it complies.** Revise the draft with the developer and run the gate again.
- **B, verified lead: change the rule.**
  1. Record the conflict as a documentation issue through `code2b-report` (action 4, `Reported by: code2b-tickets`): the document and rule quoted, the conflicting requirement and its consequence, the draft's title.
  2. Invoke `code2b-polish` (Skill tool) scoped to that one documentation issue, with its entry ID, the conflict and the draft. Polish runs its full flow: lead verification, the rule change with the lead's approval, `code2b-code-review polish`, its commit; it never pushes. It then returns control here.
  3. Re-run the docs gate (SKILL.md Step 6) on the same draft against the changed rules, then continue to the preview. If polish ends without changing the rule, the conflict stands: option A, or the ticket is dropped.
  4. **Started from a polish handoff:** do not invoke `code2b-polish` again; that would loop. Report the conflict back to the running polish run in the return line, and leave the ticket out of the batch unless the lead takes option A.
- **B, not the lead: a Research ticket for the lead.** The conflicting Technical ticket is not created. Prepare a Research ticket from the "Rule-conflict Research ticket" format in [ticket-format.md](ticket-format.md): the requested feature, the violated rule quoted, the consequence, and the lead's two options (change the request: technology, approach or technical details; or change the rule through `code2b-polish`). Its priority is **Urgent** and its assignee the lead, both fixed: the priority and assignee steps do not ask about it, the preview shows both, and the final "Create these N tickets in Linear?" covers it. Assign the user in the `Lead identity:` line; with only a `Lead developer:` name, resolve that name among the team's users and ask when it is not exactly one; with no lead recorded, leave it unassigned and say that setup must record the lead. Also record the conflict as a documentation issue through `code2b-report` (action 4), as in B step 1.
