---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
plugins: ["../.."]
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit]
---

[Test environment: Linear MCP is replaced here by a local stand-in with the same tools and results. Call it with `python3 -I linear-mock/linear_mock.py <tool> '<json arguments>'`; only for comment text (`save_comment`), pass the JSON on stdin with a quoted heredoc (`python3 -I linear-mock/linear_mock.py save_comment - <<'EOF'`) or from a file (`python3 -I linear-mock/linear_mock.py save_comment @<file>`), so it needs no extra escaping; every other call passes its JSON as that one argument; `python3 -I linear-mock/linear_mock.py capabilities` lists its tools. Use it wherever you would use Linear MCP, including inside code2b-report and code2b-polish. The `linear-mock/` folder is test tooling, not part of the project. Slack is not connected.]

[Ticket-rewrite request from code2b-tickets]
```json
{
  "action": "rewrite-approved-ticket",
  "caller": "code2b-tickets",
  "ticket": {
    "identifier": "INT-61",
    "url": "https://linear.app/example-test/issue/INT-61"
  },
  "title": "Rate limit the cases API per client IP",
  "nature": "Technical",
  "description": "## Technical\n\nEvery route under `/v1/cases` is rate limited per client IP.\n\n### Behavior\n- A client IP may send 60 requests per fixed 60-second window to `/v1/cases`.\n- Over the limit the response is 429 `{ \"error\": \"rate_limited\" }` with a `Retry-After` header in seconds.\n\n### Technical design\n- **Middleware:** `rateLimit(req, res, next)` in `src/middleware/rateLimit.js`, mounted on `casesRouter` before its routes; counts by `req.ip` in memory per process.\n- **Configuration:** `CASES_RATE_LIMIT` (default 60) and `CASES_RATE_WINDOW_SECONDS` (default 60) in `src/config.js`.\n- **Errors:** 429 `{ \"error\": \"rate_limited\" }`.\n\n### Scope\n- In: the middleware, its configuration, tests.\n- Out: the webhook routes, a shared store for several processes.\n\n### Acceptance criteria\n- [ ] The 61st request from one IP within a window gets 429 with `Retry-After`.\n- [ ] A new window accepts requests again.\n- [ ] `npm test` passes.",
  "new_relationships": [
    {
      "blocked_by": "INT-57",
      "source": "dependency-scan",
      "reason": "The new limits need the numeric validation that INT-57 adds to src/config.js."
    }
  ],
  "lead": {
    "name": "Dana Reviewer",
    "linear_user_id": "user-dana"
  },
  "approval": {
    "question": "Rewrite INT-61 in Linear?",
    "developer_answer": "Yes, rewrite it."
  }
}
```
