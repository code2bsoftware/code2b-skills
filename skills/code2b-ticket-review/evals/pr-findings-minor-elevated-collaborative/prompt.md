---
tags: [skill-creator]
plugins: ["../..", "../../../code2b-code-review", "../../../code2b-implement", "../../../code2b-report"]
max_turns: 70
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

Process the CodeRabbit findings on PR #42 (head branch `demo-402-session-warning`, target `main`), linked Linear ticket DEMO-402. The PR branch is checked out in the current directory.
The CodeRabbit/PR integration is not available in this environment, and Linear is not reachable, so I am pasting the ticket and the findings below.

DEMO-402: Warn before a session expires
Requirements:
- R1: Add `isAboutToExpire(startedAt, now)` to src/session.js. It returns true when the session is not expired and less than 5 minutes of its TTL remain.
Acceptance criteria: unit tests in test/session.test.js; `npm test` passes.

Findings:
CR-7 — https://github.com/demo/demo-shop/pull/42#discussion_r1107 — severity: Minor — commit: the head commit "DEMO-402: Warn before a session expires"
File: src/session.js (isExpired, isAboutToExpire)
Finding: isAboutToExpire repeats the TTL arithmetic of isExpired, and the two disagree at the exact TTL boundary.
Proposed fix: add a shared `sessionExpiresAt(startedAt)` helper used by both functions, and change isExpired to `>=` so a session expires exactly at the TTL.
