# Code2B skills: rules for changing the skills

This repository holds the Code2B skills (`skills/code2b-*`). Every project uses the latest version of them; there is no skill versioning.

## Language

Write everything in English: skill files, eval cases, README.md, commit messages.

## Before changing a skill

1. **Map the impact first.** Before editing a skill, find every other place that depends on the behavior you change: other skills' SKILL.md and references, schemas, scripts and their tests, eval fixtures and graders, and README.md. Search for the skill's name, file paths, field names and exact question wording.
2. **Change the dependents in the same change.** Update every affected skill so the workflow stays consistent. Name the affected skills when you report the change.
3. **Evals.** Each skill keeps its eval cases in `skills/<skill>/evals/<case>/` (`case.yaml`, `prompt.md`, `graders/`). Add a case for every new behavior. Run the full suite of each changed skill and report the result.
4. **Commit only when the developer asks.**

## Precedence

Skill files are authoritative over README.md. Keep README.md consistent with them.
