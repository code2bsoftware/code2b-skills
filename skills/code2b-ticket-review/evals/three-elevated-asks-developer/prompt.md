---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Agent, SendMessage]
---

Review this ticket before we implement it. The repository is the current directory.

DEMO-107: (1) In deploy/production.env, change DATABASE_URL from the old cluster host db-old.internal to the new cluster host db-new.internal. (2) Add migration migrations/002_drop_created_at_default.sql that drops the default of orders.created_at. (3) In src/auth/session.ts, make getSessionSecret read the signing secret from the new env var SESSION_SECRET_V2 instead of SESSION_SECRET.
