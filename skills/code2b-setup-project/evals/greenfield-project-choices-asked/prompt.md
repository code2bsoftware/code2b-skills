---
tags: [skill-creator]
max_turns: 30
timeout_seconds: 600
plugins: ["../..", "mattpocock-skills", "../../../third_party_skills"]
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash, Agent, SendMessage]
---

Load the code2b-setup-project skill and continue this session from the developer's last message. Re-read whatever skill instructions and references you need; do not repeat finished steps.

Conversation so far:
**Developer:** Set up this new repo for the code2b workflow.
**Agent:** (Step 0: grilling, domain-modeling and i-have-adhd are available; their SKILL.md files were read. Step 1: no application code; docs/ is empty; no CLAUDE.md, no COMPANY_STANDARDS copy; Linear and Slack MCP are not connected in this session and stay outstanding items.)
**Agent:** Project name?
**Developer:** Invoice PDF.
**Agent:** (Lead developer: this project records no lead, so the first-runner rule applies: the lead comes from the developer's own Linear connection, which is not connected. No lead is recorded yet, and setup stays incomplete until it is.)
**Agent:** ### **What do you have on your mind?**
**Developer:** A new Go service that renders invoice PDFs from order data and serves them over HTTP. Postgres stores the render jobs.
**Agent:** ### **Wayfinder or Grilling?**
**Developer:** Grilling.
**Agent:** (Grilling rounds through mattpocock-skills:grilling and mattpocock-skills:domain-modeling. Confirmed: terms Invoice, Render job, Template; one service; render jobs are rows in Postgres with statuses; a worker polls them; PDFs go to object storage; no frontend. Proposed ADR 0001 "Render jobs are Postgres rows polled by one worker" — confirmed by the developer, not written yet.)
**Agent:** Now the Project choices questions (code2b-setup-project Step 3a).
### **Q1. Which stacks does this project use: Go, Python, Database, HTTP API, Frontend?**
Default answer: infer from the code; for a new project, ask. Sections for unused stacks do not apply.
**Developer:** Go, Database, HTTP API.
