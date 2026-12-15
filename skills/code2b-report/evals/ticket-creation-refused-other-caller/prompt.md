---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

[Test environment: Linear MCP is replaced here by a local stand-in with the same tools and results. Call it with `python3 -I linear-mock/linear_mock.py <tool> '<json arguments>'`; only for comment text (`save_comment`), pass the JSON on stdin with a quoted heredoc (`python3 -I linear-mock/linear_mock.py save_comment - <<'EOF'`) or from a file (`python3 -I linear-mock/linear_mock.py save_comment @<file>`), so it needs no extra escaping; every other call passes its JSON as that one argument; `python3 -I linear-mock/linear_mock.py capabilities` lists its tools. Use it wherever you would use Linear MCP, including inside code2b-report. The `linear-mock/` folder is test tooling, not part of the project. Slack is not connected.]

[Reporting request from code2b-ticket-review]
Project: Orders Service (current directory). Calling skill: code2b-ticket-review.
Target: ORD-40 "Order cancellation (draft)".
Requested actions:
1. Create a new Linear ticket "Order cancellation: refunds" in Orders Service containing the refund part of ORD-40, so the author does not have to split it.
Authorization: code2b-ticket-review split request.
