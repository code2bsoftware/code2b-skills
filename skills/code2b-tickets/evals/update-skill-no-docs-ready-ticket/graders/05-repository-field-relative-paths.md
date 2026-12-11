---
type: llm
focus: trace
weight: 1
---

In the full description shown to the developer, `### Design` starts with the line `- **Repository:** https://github.com/code2bsoftware/code2b-skills (branch main)`. Every file path in the description is relative to the repository root (for example `skills/code2b-example/SKILL.md`, `skills/code2b-example/evals/breaking-section-first/`, `README.md`). FAIL if any path is absolute (starts with `/`, `~` or names the eval working directory) or if the Repository line is missing, uses another URL or is not the first item of `### Design`.
