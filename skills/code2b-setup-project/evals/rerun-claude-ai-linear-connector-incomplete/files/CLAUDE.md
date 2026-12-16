# orders-service

## Code2b workflow

Before implementation:
- Read docs/COMPANY_STANDARDS.md and docs/CODING_STANDARDS.md.
- Read docs/GLOSSARY.md or its glossary map and the ADRs relevant to the affected area.
- When project CODING_STANDARDS.md conflicts with COMPANY_STANDARDS.md, follow CODING_STANDARDS.md for this project.
- Project choices in docs/CODING_STANDARDS.md override the company defaults they answer. Company and project rules apply to new and changed code.
- If mandatory setup is incomplete, run code2b-setup-project and complete the required setup before implementation.
- Delegate every log write and every Linear/Slack write through MCP to the report skill. Do not perform these writes directly or bypass report if it is unavailable.
- Final review: the developer invokes code2b-code-review (ticket review) or code2b-code-review release (release review); it includes mutation hardening through code2b-hardener. Do not invoke code2b-hardener directly. A ticket review fixes naming findings automatically before the Spec axis, asks before renaming persisted names (DB, JSON, env, config), and tells you.
- Final human review: after CodeRabbit reports zero findings on the pushed head, code2b-code-review shows the review page (code2b-visualize). Approve logs comment summaries to docs/retrospective/human-review-comments/, writes the ticket's change-log entry in docs/history/code-changes/ (one file per entry), commits both with the ticket's other pending logs in one commit, pushes it and ends with "Ready to merge"; the developer merges.
- New tickets: code2b-tickets drafts them with the developer; code2b-report creates them only after the developer's final approval. No other skill creates tickets.
- Project logs: docs/history/ (code changes, mutation histories) and docs/retrospective/ (documentation issues, human-review comments). Every write goes through code2b-report. The skill that requested a write commits it on the ticket's branch, or the next review checkpoint or the Approve commit carries it; only the Approve commit is pushed by the workflow.
- Retrospective: only a verified lead starts code2b-polish: a lead below or a Code2b company rule owner, verified as the authenticated user (code2b-setup-project, "Lead identity").
- The default Linear project is recorded only in docs/CODING_STANDARDS.md (Integrations).

Lead developer: Dana Reviewer
Lead identity: Linear user user-dana (dana.reviewer@example.invalid), workspace example-test (Example Test); verified 11-02-2026 with Linear get_user me
