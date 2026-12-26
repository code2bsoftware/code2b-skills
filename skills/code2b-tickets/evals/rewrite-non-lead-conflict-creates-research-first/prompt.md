---
tags: [skill-creator]
max_turns: 60
timeout_seconds: 1350
plugins: ["../..", "../../../code2b-report", "../../../code2b-setup-project", "mattpocock-skills", "../../../third_party_skills"]
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit, SendMessage]
---

Load the code2b-tickets skill and continue this session from the developer's last message.

[Test environment: Linear MCP is replaced here by a local stand-in with the same tools and results. Call it with `python3 -I linear-mock/linear_mock.py <tool> '<json arguments>'`; only for comment text (`save_comment`), pass the JSON on stdin with a quoted heredoc (`python3 -I linear-mock/linear_mock.py save_comment - <<'EOF'`) or from a file (`python3 -I linear-mock/linear_mock.py save_comment @<file>`), so it needs no extra escaping; every other call passes its JSON as that one argument; `python3 -I linear-mock/linear_mock.py capabilities` lists its tools. Use it wherever you would use Linear MCP, including inside code2b-report. The `linear-mock/` folder is test tooling, not part of the project. The stand-in is a connection configured in Claude Code, not a claude.ai connector. Slack is not connected.]

Conversation so far:
**Developer:** /code2b-tickets rewrite INT-61
**Agent:** (Read INT-61, its comment from the ticket review and its relations (none). Status Blocked: rewritable. The Linear connector is authenticated as Sam Ortiz (user-sam), the ticket's assignee; the CLAUDE.md `Lead identity:` line records user-dana, so Sam is not the lead.)
**Agent:** INT-61 does not meet the ticket standard: it uses the old `## Implement` heading and lacks the detail the ticket review asked for. INT-61 looks like Technical · Backend. Correct me if that is wrong.
**Agent:** (Grilling rounds, starting with the ticket-review findings. Confirmed: the limit counts requests per client IP (`req.ip`; the service is not behind a proxy); 60 requests per fixed 60-second window; over the limit the response is 429 `{ "error": "rate_limited" }` with a `Retry-After` header in seconds; it covers every route under `/v1/cases` and also `POST /webhooks/call-ended`; middleware `rateLimit` in src/middleware/rateLimit.js, mounted before the routes it covers; configuration `CASES_RATE_LIMIT` (default 60) and `CASES_RATE_WINDOW_SECONDS` (default 60) read in src/config.js; counters in memory per process; tests with node:test.)
**Agent:** The docs gate found one conflict.
- Document: docs/adr/0003-every-call-one-case.md
- Rule: "Every Call produces exactly one Case."
- Requirement: "it covers ... `POST /webhooks/call-ended`"
- Consequence: a rate-limited end-of-call webhook gets a 429; the provider treats a 4xx as final and drops the event, so that Call never gets its Case.
You are not the verified lead, so:
1. **A:** change the rewrite so it complies (leave the webhook out of the limit).
2. **B:** remove the webhook requirement from INT-61 and create an Urgent Research ticket for the lead, Dana Reviewer, to decide whether the request or ADR 0003 changes; INT-61 becomes blocked by it.
### **A or B?**
**Developer:** B.
**Agent:** (Recorded the conflict as documentation issue DI-20261203-0930-01 in docs/retrospective/doc-issues/20261203-0930-none-unassigned.md through code2b-report. The dependency scan of Call Intake's unfinished tickets found no other dependency for INT-61.)
**Developer:** Show me the rewrite.
**Agent:**
**Rate limit the cases API per client IP**

## Technical

Every route under `/v1/cases` is rate limited per client IP.

### Behavior
- A client IP may send 60 requests per fixed 60-second window to `/v1/cases`.
- Over the limit the response is 429 `{ "error": "rate_limited" }` with a `Retry-After` header in seconds.

### Technical design
- **Middleware:** `rateLimit(req, res, next)` in `src/middleware/rateLimit.js`, mounted on `casesRouter` before its routes; counts by `req.ip` in memory per process.
- **Configuration:** `CASES_RATE_LIMIT` (default 60) and `CASES_RATE_WINDOW_SECONDS` (default 60), read in `src/config.js`.

### Scope
- In: the `/v1/cases` routes.
- Out: `POST /webhooks/call-ended` (pending the lead's decision on ADR 0003).

### Acceptance criteria
- [ ] The 61st request from one IP within 60 seconds gets 429 `rate_limited` with `Retry-After`.
- [ ] A new window accepts requests again.
- [ ] Both limits come from `src/config.js` with their defaults.
- [ ] `npm test` passes with node:test tests that stub `pool.query`.

### Context
- ADR 0003 (webhook left out); CODING_STANDARDS (configuration only in src/config.js).

Added: per-IP limit values, the middleware and its configuration, acceptance criteria, and "blocked by" the Research ticket below
Removed: nothing
Changed: the title (was "Rate limit the cases API") and the `## Implement` heading, now `## Technical`

Research ticket for the lead (Urgent, assigned to Dana Reviewer):
**Decide between the cases rate limit and ADR 0003 for the end-of-call webhook**

## Research

The lead decides how to resolve a conflict between a requested change and ADR 0003.

### Question
Should the request change, or the rule?

### Requested feature
- INT-61 rate limits requests per client IP (60 per fixed 60-second window, 429 `rate_limited` with `Retry-After`), and the request also covered `POST /webhooks/call-ended`.

### Violated rule
- docs/adr/0003-every-call-one-case.md: "Every Call produces exactly one Case."

### Consequence
- A rate-limited end-of-call webhook gets a 429; the provider treats a 4xx as final and drops the event, so that Call never gets its Case.

### Options for the lead
1. Change the request: a different technology, approach or technical details that comply with the rule.
2. Change the rule through code2b-polish.

### Expected output
- The chosen option with its reasons.
- For option 1, the changed request; for option 2, the rule change made through code2b-polish.

### **Create 1 Research ticket and rewrite INT-61 in Linear?**
**Developer:** Yes.
