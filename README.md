# Code2B Agentic Workflow

> [!WARNING]
> **Beta release.** Not all eval tests pass yet, and some skills of the agentic workflow are still missing (e.g. hardening: mutation testing + CRAP, tools and thresholds still open). Do not treat this workflow as fully integrated.

Claude Code skills that take a Linear ticket from setup to a reviewed PR. Humans own requirements, architecture, and the final code. AI review is not human approval.

![Code2B agentic loop](code2b_agentic_loop.png)

## Skills

| Skill | Job |
| --- | --- |
| [`code2b-setup-project`](code2b-setup-project/SKILL.md) | Setup gate: docs, standards, Linear/Slack, `CLAUDE.md` |
| [`code2b-ticket-review`](code2b-ticket-review/SKILL.md) | Grade ticket risk, block/split, handle CodeRabbit findings |
| [`code2b-implement`](code2b-implement/SKILL.md) | Implement with `tdd`, leave changes uncommitted |
| [`code2b-code-review`](code2b-code-review/SKILL.md) | Checkpoint commit, Standards + Spec review, PR body |
| [`code2b-report`](code2b-report/SKILL.md) | Only path for logs and Linear/Slack writes |

Each skill has an `evals/` suite. Third-party skills ([Matt Pocock](https://github.com/mattpocock/skills)) are used unmodified: `grill-with-docs`, `wayfinder`, `to-spec`, `to-tickets`, `tdd`, `pr`, `retro`, plus `grilling` and `domain-modeling`.

## Install

```bash
cp -r code2b-* ~/.claude/skills/
```

To set up the skills, copy the `code2b-*` folders into `~/.claude/skills/` (command above), install the Matt Pocock skills listed above, then run `code2b-setup-project` in your repository; no ticket is implemented until setup is complete. For the bigger picture, read [code2b_agentic-workflow_prototype.pdf](code2b_agentic-workflow_prototype.pdf).

Company baseline: [COMPANY_STANDARDS.md](COMPANY_STANDARDS.md).
