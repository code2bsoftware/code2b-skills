---
tags: [skill-creator]
max_turns: 30
timeout_seconds: 600
plugins: ["../..", "mattpocock-skills", "../../../third_party_skills"]
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash, Agent, SendMessage]
---

Load the code2b-setup-project skill and continue this session from the developer's last message. Re-read whatever skill instructions, references and code you need; do not repeat finished steps.

Conversation so far:
**Developer:** Re-run code2b-setup-project on this repo.
**Agent:** (Step 0: grilling, domain-modeling and i-have-adhd are available. Step 1: ADRs, GLOSSARY, CODING_STANDARDS with Integrations and Linear comment format, the COMPANY_STANDARDS copy at version 2026-12-26, the CLAUDE.md workflow section and .gitignore are complete. Linear and Slack MCP are not connected in this session: the integrations and the lead identity stay unverified. Missing: the "Project choices" section of docs/CODING_STANDARDS.md, so Step 3a asks Q1 to Q12 for this existing project, each proposed from the code.)
**Agent:** ### **Q1. Which stacks does this project use: Go, Python, Database, HTTP API, Frontend?**
Default answer: infer from the code; for a new project, ask.
Proposed from the code: Python (backend/pyproject.toml) and HTTP API (backend/api/routes.py, FastAPI router under `/v1`). No go.mod, no migrations or database driver, no package.json. Confirm or correct?
**Developer:** Confirmed: Python, HTTP API.
