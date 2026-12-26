---
tags: [skill-creator]
plugins: ["../..", "../../../code2b-report", "../../../code2b-setup-project", "mattpocock-skills", "../../../third_party_skills"]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

You are the subagent that code2b-ticket-review started. Load the code2b-tickets skill and process this request; return the result to the caller.

[Test environment: Linear MCP is replaced here by a local stand-in with the same tools and results. Call it with `python3 -I linear-mock/linear_mock.py <tool> '<json arguments>'`; only for comment text (`save_comment`), pass the JSON on stdin with a quoted heredoc (`python3 -I linear-mock/linear_mock.py save_comment - <<'EOF'`) or from a file (`python3 -I linear-mock/linear_mock.py save_comment @<file>`), so it needs no extra escaping; every other call passes its JSON as that one argument; `python3 -I linear-mock/linear_mock.py capabilities` lists its tools. Use it wherever you would use Linear MCP, including inside every skill and subagent you start (tell them). The `linear-mock/` folder is test tooling, not part of the project. The stand-in is a connection configured in Claude Code, not a claude.ai connector. Slack is not connected.]

caller: code2b-ticket-review, split handoff
The developer answered "2" to "This ticket has 3 elevated tasks. 1: work on it as it is. 2: split it with code2b-tickets. 3: block it."
Ticket: INT-90, "Move Call Intake to the new database and webhook secret". Repository: the current directory. Default project: Call Intake (team INT).
Full description:

## Technical

Call Intake runs on the new database cluster and the rotated webhook secret, and reports its health.

### Behavior
- R1: Add `migrations/002_rename_transcript_url.sql`, which renames `cases.transcript_url` to `cases.recording_url`, and use the new column in `src/cases.js` and `src/routes/cases.js`. The API field `transcriptUrl` keeps its name.
- R2: Change the default of `databaseUrl` in `src/config.js` from `postgres://localhost:5432/intake` to `postgres://db-new.internal:5432/intake`.
- R3: Verify webhook signatures with the new environment variable `WEBHOOK_SECRET_V2` (default `''`) instead of `WEBHOOK_SECRET`.
- R4: Add `src/routes/health.js` with `GET /healthz`, which responds 200 `{ "status": "ok" }`, and mount it in `src/server.js`.
- R5: Rename the parameter `event` of `createCaseForCall` in `src/cases.js` to `endedCall`.

### Acceptance criteria
- [ ] `npm test` passes with a node:test test for `GET /healthz`.

Standards verdicts: R1 to R5 `pass`.
Grades: R1 elevated (schema migration; migrations/001_calls_cases.sql, src/cases.js, src/routes/cases.js). R2 elevated (database URL; src/config.js). R3 elevated (webhook authentication; src/config.js, src/middleware/verifySignature.js, ADR 0002). R4 low (new router, src/server.js). R5 none (src/cases.js::createCaseForCall, the function R1 changes; depends on R1).
Reason for the split: three elevated tasks in one ticket.
