---
tags: [skill-creator]
max_turns: 60
timeout_seconds: 1350
plugins: ["../..", "../../../code2b-report", "../../../code2b-setup-project", "mattpocock-skills", "../../../third_party_skills"]
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit, SendMessage]
---

Load the code2b-tickets skill and continue this session from the developer's last message.

[Test environment: Linear MCP is replaced here by a local stand-in with the same tools and results. Call it with `python3 -I linear-mock/linear_mock.py <tool> '<json arguments>'`; only for comment text (`save_comment`), pass the JSON on stdin with a quoted heredoc (`python3 -I linear-mock/linear_mock.py save_comment - <<'EOF'`) or from a file (`python3 -I linear-mock/linear_mock.py save_comment @<file>`), so it needs no extra escaping; every other call passes its JSON as that one argument; `python3 -I linear-mock/linear_mock.py capabilities` lists its tools. Use it wherever you would use Linear MCP, including inside code2b-report and code2b-polish. The `linear-mock/` folder is test tooling, not part of the project. The stand-in is a connection configured in Claude Code, not a claude.ai connector. Slack is not connected.]

Conversation so far:
**Developer:** /code2b-tickets rewrite INT-61
**Agent:** (Read INT-61, its comment from the ticket review and its relations (none). Status Blocked: rewritable. The Linear connector is authenticated as Sam Ortiz (user-sam), the ticket's assignee.)
**Agent:** INT-61 does not meet the ticket standard: it uses the old `## Implement` heading and lacks the detail the ticket review asked for. INT-61 looks like Technical · Backend. Correct me if that is wrong.
**Agent:** (Grilling rounds, starting with the ticket-review findings. Confirmed: the limit counts requests per client IP (`req.ip`; the service is not behind a proxy); 60 requests per fixed 60-second window; over the limit the response is 429 `{ "error": "rate_limited" }` with a `Retry-After` header in seconds; it covers every route under `/v1/cases`; middleware `rateLimit` in src/middleware/rateLimit.js, mounted on `casesRouter` before its routes; configuration `CASES_RATE_LIMIT` (default 60) and `CASES_RATE_WINDOW_SECONDS` (default 60) read in src/config.js; counters in memory per process; tests with node:test.)
**Developer:** That's everything. Show me the rewrite.
