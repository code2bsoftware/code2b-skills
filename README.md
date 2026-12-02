# Code2B Agentic Workflow

> [!WARNING]
> **Beta release.** Not all eval tests pass yet. Mutation hardening (`code2b-hardener`) is authored but its Go/Python tool profiles are not validated against real projects; CRAP and DRY analysis are not part of the workflow. Do not treat this workflow as fully integrated.

Claude Code skills that take a project from setup and ticket creation to a reviewed PR. Humans own requirements, architecture, and the final code. AI review is not human approval.

![Code2B agentic loop](code2b_agentic_loop.png)

## Skills

| Skill | Job |
| --- | --- |
| [`code2b-setup-project`](skills/code2b-setup-project/SKILL.md) | Setup gate: intake (project name, lead developer, Linear/Slack MCP, Wayfinder or Grilling), verified lead identity, docs, standards, `CLAUDE.md`, ignore rules, log-layout migration, mutation profiles; optional handoff to `code2b-tickets` |
| [`code2b-tickets`](skills/code2b-tickets/SKILL.md) | Turn a request or the setup conversation into approved Research/Implement tickets for one Linear project: preview → priority → assignee → "Create these N tickets in Linear?" |
| [`code2b-ticket-review`](skills/code2b-ticket-review/SKILL.md) | Grade ticket risk, block/split, handle CodeRabbit findings |
| [`code2b-implement`](skills/code2b-implement/SKILL.md) | Implement with `tdd`, leave changes uncommitted; approved hardener test tasks |
| [`code2b-code-review`](skills/code2b-code-review/SKILL.md) | Final review: ticket (`code2b-code-review`), release (`code2b-code-review release`) or polish (`code2b-code-review polish`, started by `code2b-polish`); Standards + Spec, hardening loop, PR body for tickets |
| [`code2b-hardener`](skills/code2b-hardener/SKILL.md) | Internal mutation testing called only by the final review (`diff-and-impact` / `full`) |
| [`code2b-visualize`](skills/code2b-visualize/SKILL.md) | Final human-review page in VS Code after CodeRabbit clearance: before/after diagrams, full ticket diff, elevated blocks, optional line comments; optional polish-mode page for all changes of a polish run |
| [`code2b-polish`](skills/code2b-polish/SKILL.md) | Project retrospective the verified lead developer starts: processes doc issues, human-review comments and code-change problems with Matt Pocock's `retro` method, one approved change at a time; polish review, optional visual review, `lead-dev polished` commit, PR text |
| [`code2b-report`](skills/code2b-report/SKILL.md) | Only path for logs (`docs/history/`, `docs/retrospective/`) and Linear/Slack writes, including creation of ticket batches the developer approved in `code2b-tickets`, the log-layout migration and polish records |

Ticket creation: `code2b-tickets` runs standalone (with or without a request or a repository; no `docs/` needed) or as the optional end of `code2b-setup-project` ("Do you wish to create tickets from this session?"). It confirms one Linear project first (the default comes only from the "Integrations" section of `docs/CODING_STANDARDS.md`), drafts English tickets marked `## Research` or `## Implement`, and hands the approved batch to `code2b-report`, which creates the tickets and the confirmed blocking relationships. On success the answer is the ticket links; review and implementation start only when the developer starts them. No other skill creates tickets.

Final review flow: checks and baseline tests → Standards + Spec → hardening → developer-approved test-only repairs by `code2b-implement` → new snapshot, both axes again on the complete diff, selective revalidation → finalize → developer pushes; CodeRabbit cycles until it reports zero findings → final human review page (`code2b-visualize`) → Approve → comment summaries appended to `docs/retrospective/human-review-comments.md`, committed and pushed alone → "Ready to merge" (the developer merges). The diagram and the workflow PDF ([code2b-agentic-workflow.pdf](code2b-agentic-workflow.pdf)) show this flow; where they differ from the skill files, the skill files are authoritative.

Project logs:

| File | Content | Written by |
| --- | --- | --- |
| `docs/history/code-changes.md` | change history per reviewed ticket; `Polish` status per entry | `code2b-report` |
| `docs/history/diff_mutations.md`, `docs/history/full_mutations.md` | mutation-testing histories | `code2b-report` |
| `docs/retrospective/doc-issues.md` | documentation issues and standards deviations (replaces the old Slack Canvas) | `code2b-report` |
| `docs/retrospective/human-review-comments.md` | summaries of final human-review comments | `code2b-report` |

Older layouts (`docs/log/`, `docs/logs/comments.md`, a documentation-issues Canvas) are migrated by `code2b-setup-project` without losing entries; the Canvas itself is never cleared.

Retrospective (`code2b-polish`): only the lead developer recorded in `CLAUDE.md` starts it, and proposals and writes wait until the Linear or Slack connector shows it is authenticated as that lead. It reads the project documents first, then the two retrospective files and the Problems and Code smells of unprocessed `code-changes` entries, applies `retro`'s categories, and proposes one change at a time (CODING_STANDARDS, glossary, superseding ADRs, deterministic checks, approved repairs; never COMPANY_STANDARDS or skills). A new check that exposes defects leads to the lead's choice: tickets through `code2b-tickets`, or individually approved repairs. Then `code2b-code-review polish` reviews the complete diff (no CodeRabbit), the lead may view all changes in `code2b-visualize`, `code2b-report` sets each entry's `Polish` status and removes processed retrospective entries, and one local commit `lead-dev polished` is made with PR text from `pr`. The lead pushes.

Each skill has an `evals/` suite. Evals that need git cannot run inside the `claude plugin eval` sandbox (it blocks `git`); those cases need a manual run. Run a suite from the `skills/` root so cases can load sibling skills, for example `claude plugin eval skills --eval-dir code2b-tickets/evals --scaffold --allow-tools Bash Write Edit`; a case's `plugins:` list replaces the default plugin, so it names the skill under test (`../..`) first. Ticket evals use a local Linear MCP stand-in (`linear-mock/` in the case); it is stateless because the eval sandbox is read-only for Bash, and makes no remote calls. Third-party skills ([Matt Pocock](https://github.com/mattpocock/skills)) are used unmodified: `grill-with-docs`, `wayfinder`, `to-tickets`, `tdd`, `pr`, `retro`, plus `grilling`, `domain-modeling` and `writing-for-agents`. `wayfinder`, `to-tickets` and `retro` are user-invoked, so the workflow reads their installed instructions and applies their planning principles under the Code2B contract (no direct tracker writes, labels or local ticket files); `to-spec` is not used. `code2b-setup-project` also requires [`i-have-adhd`](https://github.com/ayghri/i-have-adhd): every ADR, GLOSSARY and CODING_STANDARDS file it writes into `docs/` is English and styled with that skill. `code2b-implement` uses it too: every code comment it writes is short and clear, styled with that skill. `code2b-tickets` requires it for every ticket title and description, and `code2b-polish` for every document it changes.

Questions to the developer: every Code2B skill writes a question, approval request or choice addressed to the developer as a bold level-3 Markdown heading (`### **Create these 3 tickets in Linear?**`), or bold text alone where headings do not render, with the exact wording unchanged.

`code2b-code-review` always runs on Claude Opus 5.5 at high effort: its frontmatter sets it for `/code2b-code-review`, and its Standards, Spec and triage sub-agents are started with `model: opus`, `effort: high`. The other skills run at the session default (medium on Opus 5.5).

## Install

```bash
cp -r skills/code2b-* ~/.claude/skills/
```

To set up the skills, copy the `code2b-*` folders into `~/.claude/skills/` (command above), install the Matt Pocock skills listed above and the `i-have-adhd` plugin, then run `code2b-setup-project` in your repository; no ticket is implemented until setup is complete. For the bigger picture, read [code2b-agentic-workflow.pdf](code2b-agentic-workflow.pdf).

The final human review needs VS Code with its `code` CLI; `code2b-setup-project` offers to install the bundled review-page opener extension. `code2b-visualize` needs Python 3 (standard library only); its tests are in `skills/code2b-visualize/tests/` (`python3 -I -m unittest discover -s tests`, `node --test tests/review-core.test.js`; the browser test also needs Chromium). `code2b-report`'s log tool (`scripts/logtool.py`, standard library) has its tests in `skills/code2b-report/tests/`.

Company baseline: [COMPANY_STANDARDS.md](COMPANY_STANDARDS.md).
