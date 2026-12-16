# Code2B Agentic Workflow: rules for changing the skills

This repository holds the Code2B skills (`skills/code2b-*`). Every project uses the latest version of them; there is no skill versioning.

## Language (mandatory)

- **Talk to the developer in Their native language.** Every reply, question and explanation addressed to the developer in this session is in their native language. The always-on `i-have-adhd` style still applies on top of this.
- **Write everything else in English.** Code, code comments, commit messages, PR text, skill files, README.md, docs, logs, Linear tickets and comments, Slack messages: always English, even when the developer writes in their native language.

## Before changing a skill

1. **Map the impact first.** Before editing a skill, find every other place that depends on the behavior you change: other skills' SKILL.md and references, schemas, scripts and their tests, eval fixtures and graders, and README.md. Search for the skill's name, file paths, field names and exact question wording.
2. **Change the dependents in the same change.** Update every affected skill so the workflow stays consistent: the shared contract in `code2b-setup-project`, who may invoke whom, request formats, and log paths. Name the affected skills when you report the change.
3. **New project obligation, new setup check.** When a change adds something a project must have (a file, a section, a log layout, a recorded value, an integration), add the matching check to `code2b-setup-project` Step 1 and a repair path. Re-running setup then brings existing projects up to date by fixing only what differs.

## Precedence

Skill files are authoritative over README.md, the diagram (`loop.png`) and the workflow PDF (`workflow.pdf`). Keep README.md consistent with them.
