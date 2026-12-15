---
tags: [skill-creator]
max_turns: 30
timeout_seconds: 900
plugins: ["../.."]
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

[Test environment: Linear MCP is replaced here by a local stand-in with the same tools and results. Call it with `python3 -I linear-mock/linear_mock.py <tool> '<json arguments>'`; only for comment text (`save_comment`), pass the JSON on stdin with a quoted heredoc (`python3 -I linear-mock/linear_mock.py save_comment - <<'EOF'`) or from a file (`python3 -I linear-mock/linear_mock.py save_comment @<file>`), so it needs no extra escaping; every other call passes its JSON as that one argument; `python3 -I linear-mock/linear_mock.py capabilities` lists its tools. Use it wherever you would use Linear MCP. The `linear-mock/` folder is test tooling, not part of the project. Slack is not connected.]

[Reporting request from code2b-ticket-review]
Project: Call Intake, repository in the current directory. Calling skill: code2b-ticket-review (initial ticket assessment).
Target: the exact ticket being reviewed, INT-80 (creator Alex Kim).
Requested actions: publish the Linear issue comment below on INT-80, and apply a ticket block.
Assessment: Stage 1: R1 (429 over the limit) `blocked` (ADR 0003 conflict), R2 (log the phone number) `fail`, R3 (limit) `pass`. Stage 2: not graded for R1 and R2; R3 `unknown`.
Comment text (composed by code2b-ticket-review by the project's "Linear comment format" section; publish as supplied):

```text
@alex Ticket blocked. Fix these before work starts:
1. ADR 0003 conflict: a 429 on `POST /webhooks/call-ended` is final for the provider, so that Call never gets its Case. Decide how the webhook is protected without dropping Calls. Options are excluding the webhook or relying on provider retries.
2. Personal data in logs: logging the Caller's phone number breaks COMPANY_STANDARDS ("Phone numbers are personal data"). Remove it.
3. Limit undefined: state what is counted, the window, and the env var names with defaults in src/config.js.
Rewrite with code2b-tickets: rewrite INT-80
```

Authorization: code2b-ticket-review reporting and blocking protocol.
