# Code2B Agentic Workflow

> [!WARNING]
> **Beta release.** Not all eval tests pass yet. Mutation hardening (`code2b-hardener`) is authored but its Go/Python tool profiles are not validated against real projects; CRAP and DRY analysis are not part of the workflow. Do not treat this workflow as fully integrated.

Claude Code skills that take a Linear ticket from setup to a reviewed PR. Humans own requirements, architecture, and the final code. AI review is not human approval.

![Code2B agentic loop](code2b_agentic_loop.png)

## Skills

| Skill | Job |
| --- | --- |
| [`code2b-setup-project`](skills/code2b-setup-project/SKILL.md) | Setup gate: docs, standards, Linear/Slack, `CLAUDE.md`, ignore rules, mutation profiles |
| [`code2b-ticket-review`](skills/code2b-ticket-review/SKILL.md) | Grade ticket risk, block/split, handle CodeRabbit findings |
| [`code2b-implement`](skills/code2b-implement/SKILL.md) | Implement with `tdd`, leave changes uncommitted; approved hardener test tasks |
| [`code2b-code-review`](skills/code2b-code-review/SKILL.md) | Final review: ticket (`code2b-code-review`) or release (`code2b-code-review release`); checkpoint, Standards + Spec, hardening loop, PR body |
| [`code2b-hardener`](skills/code2b-hardener/SKILL.md) | Internal mutation testing called only by the final review (`diff-and-impact` / `full`) |
| [`code2b-report`](skills/code2b-report/SKILL.md) | Only path for logs (incl. mutation histories) and Linear/Slack writes |

Final review flow: checks and baseline tests → Standards + Spec → hardening → developer-approved test-only repairs by `code2b-implement` → new snapshot, both axes again on the complete diff, selective revalidation → finalize. The diagram and the PDF prototype show this flow; where they differ from the skill files, the skill files are authoritative.

Each skill has an `evals/` suite. Evals that need git cannot run inside the `claude plugin eval` sandbox (it blocks `git`); those cases need a manual run. Third-party skills ([Matt Pocock](https://github.com/mattpocock/skills)) are used unmodified: `grill-with-docs`, `wayfinder`, `to-spec`, `to-tickets`, `tdd`, `pr`, `retro`, plus `grilling` and `domain-modeling`. `code2b-setup-project` also requires [`i-have-adhd`](https://github.com/ayghri/i-have-adhd): every ADR, GLOSSARY and CODING_STANDARDS file it writes into `docs/` is English and styled with that skill.

## Install

```bash
cp -r skills/code2b-* ~/.claude/skills/
```

To set up the skills, copy the `code2b-*` folders into `~/.claude/skills/` (command above), install the Matt Pocock skills listed above and the `i-have-adhd` plugin, then run `code2b-setup-project` in your repository; no ticket is implemented until setup is complete. For the bigger picture, read [code2b_agentic-workflow_prototype.pdf](code2b_agentic-workflow_prototype.pdf).

Company baseline: [COMPANY_STANDARDS.md](COMPANY_STANDARDS.md).
