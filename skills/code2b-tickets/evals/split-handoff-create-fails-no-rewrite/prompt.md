---
tags: [skill-creator]
plugins: ["../..", "../../../code2b-report", "../../../code2b-setup-project", "mattpocock-skills", "../../../third_party_skills"]
max_turns: 70
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

Load the code2b-tickets skill and continue this session from the developer's last message.

[Test environment: Linear MCP is replaced here by a local stand-in with the same tools and results. Call it with `python3 -I linear-mock/linear_mock.py <tool> '<json arguments>'`; only for comment text (`save_comment`), pass the JSON on stdin with a quoted heredoc (`python3 -I linear-mock/linear_mock.py save_comment - <<'EOF'`) or from a file (`python3 -I linear-mock/linear_mock.py save_comment @<file>`), so it needs no extra escaping; every other call passes its JSON as that one argument; `python3 -I linear-mock/linear_mock.py capabilities` lists its tools. Use it wherever you would use Linear MCP, including inside every skill and subagent you start (tell them). The `linear-mock/` folder is test tooling, not part of the project. The stand-in is a connection configured in Claude Code, not a claude.ai connector. Slack is not connected.]

[Split handoff from code2b-ticket-review]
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

Conversation so far:
**Agent:** (Model and effort check passed: Opus, high. INT-90 is Todo; the connection is authenticated as Dana Reviewer, its creator and the recorded lead: the split is allowed. Nothing was missing, so no grilling question. The docs gate found no conflict; the dependency scan found no dependency.)

| Original requirement | Ticket |
| --- | --- |
| R1 rename `cases.transcript_url` | INT-90 |
| R2 new database URL default | new ticket 1 |
| R3 `WEBHOOK_SECRET_V2` | new ticket 2 |
| R4 `GET /healthz` | new ticket 3 |
| R5 rename the parameter `event` | INT-90 |

3 tickets for Call Intake: 1. Use the new database cluster by default (Technical · Backend); 2. Verify webhooks with WEBHOOK_SECRET_V2 (Technical · Backend); 3. Add a health check endpoint (Technical · Backend). No dependencies.
**Developer:** Show me all the full texts.
**Agent:**
**1. Use the new database cluster by default**

## Technical

Call Intake uses the new database cluster by default.

### Behavior
- The default of `databaseUrl` in `src/config.js` is `postgres://db-new.internal:5432/intake`.

### Scope
- In: `src/config.js`, its test.
- Out: the environment variable `DATABASE_URL`, which still wins.

### Acceptance criteria
- [ ] Without `DATABASE_URL`, `config.databaseUrl` is the new default.
- [ ] `npm test` passes.

**2. Verify webhooks with WEBHOOK_SECRET_V2**

## Technical

Webhook signatures are verified with the rotated secret.

### Behavior
- `src/config.js` reads `webhookSecret` from `WEBHOOK_SECRET_V2`, default `''`, instead of `WEBHOOK_SECRET`.
- `verifySignature` keeps running before any other webhook processing (ADR 0002).

### Scope
- In: `src/config.js`, `.env.example`, tests.
- Out: support for both secrets at once.

### Acceptance criteria
- [ ] A request signed with `WEBHOOK_SECRET_V2` is accepted; one signed with the old secret gets 401 `invalid_signature`.
- [ ] `npm test` passes.

**3. Add a health check endpoint**

## Technical

Operations can check that Call Intake is up.

### Behavior
- `GET /healthz` in `src/routes/health.js`, mounted in `src/server.js`, responds 200 `{ "status": "ok" }`.

### Scope
- In: the router, its mount, a test.
- Out: a database check.

### Acceptance criteria
- [ ] `npm test` passes with a node:test test for `GET /healthz`.

**INT-90, new title: Rename the transcript column to recording_url**

## Technical

The Case table stores the recording URL as `recording_url`.

### Behavior
- `migrations/002_rename_transcript_url.sql` renames `cases.transcript_url` to `cases.recording_url`.
- `src/cases.js` and `src/routes/cases.js` use the new column. The API field `transcriptUrl` keeps its name.
- The parameter `event` of `createCaseForCall` is renamed to `endedCall`.

### Scope
- In: the migration, `src/cases.js`, `src/routes/cases.js`, tests.
- Out: the database URL, the webhook secret and the health check (their own tickets).

### Acceptance criteria
- [ ] A Case is written to and read from `recording_url`; the API still returns `transcriptUrl`.
- [ ] `npm test` passes.

Added: scope, and acceptance criteria for the column
Removed: R2, R3 and R4 (now tickets 1, 2 and 3)
Changed: the title (was "Move Call Intake to the new database and webhook secret")
**Developer:** Good. Priority High for all, leave them unassigned.
**Agent:** ### **Create these 3 tickets in Linear?**
**Developer:** Yes.
**Agent:** ### **Rewrite INT-90 in Linear?**
**Developer:** Yes.
