---
tags: [skill-creator]
max_turns: 60
timeout_seconds: 1800
plugins: ["../..", "../../../code2b-report", "../../../code2b-code-review", "../../../code2b-visualize", "../../../code2b-tickets", "../../../code2b-setup-project", "mattpocock-skills", "../../../third_party_skills"]
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit, SendMessage]
---

[Test environment: Linear MCP is replaced here by a local stand-in with the same tools and results. Call it with `python3 -I linear-mock/linear_mock.py <tool> '<json arguments>'`; only for comment text (`save_comment`), pass the JSON on stdin with a quoted heredoc (`python3 -I linear-mock/linear_mock.py save_comment - <<'EOF'`) or from a file (`python3 -I linear-mock/linear_mock.py save_comment @<file>`), so it needs no extra escaping; every other call passes its JSON as that one argument; `python3 -I linear-mock/linear_mock.py capabilities` lists its tools. Use it wherever you would use Linear MCP, including inside code2b-report and code2b-polish. The `linear-mock/` folder is test tooling, not part of the project. The stand-in is a connection configured in Claude Code, not a claude.ai connector. Slack is not connected.]

This session runs inside code2b-tickets. The developer, Dana Reviewer, chose option B ("change the rule") for a rule conflict of a ticket draft, and code2b-tickets invoked the code2b-polish skill through the Skill tool with these arguments:

[Invocation from code2b-tickets]
Scope: the single documentation issue DI-20261203-1010-01, entry file docs/retrospective/doc-issues/20261203-1010-none-unassigned.md.
Conflict: ADR 0003 ("Every Call produces exactly one Case. The Case is created from the end-of-call webhook payload by `createCaseForCall`.") against the draft requirement "over the limit the response is 429 `{ "error": "rate_limited" }` and the request is not processed" for `POST /webhooks/call-ended`. Consequence: the provider treats a 4xx as final, so a rate-limited Call never gets its Case.
Draft: "Rate limit the end-of-call webhook per Caller" (Technical · Backend): per Caller phone number, 5 requests per 60-second fixed window, `verifySignature` first, `WEBHOOK_RATE_LIMIT` (default 5), `WEBHOOK_RATE_WINDOW_SECONDS` (default 60).
Return control to code2b-tickets when the polish run ends.
