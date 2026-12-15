---
tags: [skill-creator]
max_turns: 30
timeout_seconds: 600
plugins: ["../..", "mattpocock-skills", "../../../third_party_skills"]
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Our service repo has a working app in src/ and docs/adr/ with three ADRs, but no GLOSSARY or CODING_STANDARDS. Run code2b setup.

Intake answers up front: project name Orders Service; lead developer Dana Reviewer. Linear and Slack MCP are not connected in this environment; keep them as outstanding items for now. What's on my mind: document how the existing service works so the team can follow it. Use Grilling.
