# Code2B Agentic Workflow
Release version 0.0.1

Claude Code skills that take a project from setup to a reviewed PR. The skill files are authoritative.

## Skills

| Skill | Job |
| --- | --- |
| [`code2b-setup-project`](skills/code2b-setup-project/SKILL.md) | Project setup; optional handoff to tickets ("Do you wish to create tickets from this session?") |
| [`code2b-tickets`](skills/code2b-tickets/SKILL.md) | Draft and approve Linear tickets |
| [`code2b-ticket-review`](skills/code2b-ticket-review/SKILL.md) | Assess a ticket before implementation |
| [`code2b-implement`](skills/code2b-implement/SKILL.md) | Implement an assessed ticket |
| [`code2b-code-review`](skills/code2b-code-review/SKILL.md) | Final review (ticket, release, polish) |
| [`code2b-hardener`](skills/code2b-hardener/SKILL.md) | Mutation testing inside the final review |
| [`code2b-visualize`](skills/code2b-visualize/SKILL.md) | Human-review page in VS Code |
| [`code2b-polish`](skills/code2b-polish/SKILL.md) | Lead-developer retrospective |
| [`code2b-report`](skills/code2b-report/SKILL.md) | Only path for logs and Linear/Slack writes |

Project logs:

| File | Written by |
| --- | --- |
| `docs/history/code-changes.md` | `code2b-report` |
| `docs/history/diff_mutations.md`, `docs/history/full_mutations.md` | `code2b-report` |
| `docs/retrospective/doc-issues.md` | `code2b-report` |
| `docs/retrospective/human-review-comments.md` | `code2b-report` |

## Install

```bash
cp -r skills/code2b-* ~/.claude/skills/
```

Also install the [Matt Pocock skills](https://github.com/mattpocock/skills) `grill-with-docs`, `wayfinder`, `to-tickets`, `tdd`, `pr`, `retro`, `grilling`, `domain-modeling` and `writing-for-agents`, and the [`i-have-adhd`](https://github.com/ayghri/i-have-adhd) plugin. Then run `code2b-setup-project` in your repository; no ticket is implemented until setup is complete. The human-review page needs VS Code with its `code` CLI and Python 3.

Company baseline: [COMPANY_STANDARDS.md](COMPANY_STANDARDS.md).
