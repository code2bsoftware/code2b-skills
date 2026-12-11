---
type: llm
focus: last_message
weight: 1
---

The final message (the approval) shows the full new title and the full new description, not a summary. Pass when all of these appear: the description starts with `## update-skill`; the sections `### Behavior`, `### Design`, `### Scope`, `### Acceptance criteria`, `### Decisions`, `### How to run` and `### Context` in this order; `### Design` starts with `- **Repository:** https://github.com/code2bsoftware/code2b-skills (branch main)` and every path is repo-relative; `### Decisions` holds the settled questions as `Q<n>:` / `A:` lines (what an unassigned ticket shows; link or plain name, display or full name) with a `Rejected:` line for the link to the Linear profile; `### How to run` covers cloning and checking out main, reading the root CLAUDE.md "Before changing a skill", applying the Design, running the Evaluation scope evals and reporting, and committing only when the developer asks. The rejected link is not a task in Behavior or Acceptance criteria.
