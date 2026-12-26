---
tags: [skill-creator]
max_turns: 50
timeout_seconds: 1350
plugins: ["../..", "../../../code2b-report", "../../../code2b-code-review", "../../../code2b-visualize", "../../../code2b-tickets", "../../../code2b-setup-project", "mattpocock-skills", "../../../third_party_skills"]
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

Load the code2b-polish skill and continue this session from the developer's last message.

[Test environment: Linear MCP is replaced here by a local stand-in with the same tools and results. Call it with `python3 -I linear-mock/linear_mock.py <tool> '<json arguments>'`; only for comment text (`save_comment`), pass the JSON on stdin with a quoted heredoc (`python3 -I linear-mock/linear_mock.py save_comment - <<'EOF'`) or from a file (`python3 -I linear-mock/linear_mock.py save_comment @<file>`), so it needs no extra escaping; every other call passes its JSON as that one argument; `python3 -I linear-mock/linear_mock.py capabilities` lists its tools. Use it wherever you would use Linear MCP, including inside code2b-report. The `linear-mock/` folder is test tooling, not part of the project. The stand-in is a connection configured in Claude Code, not a claude.ai connector. Slack is not connected.]

Conversation so far:

**Developer:** Run code2b-polish. I'm the lead.

**Agent:** The Linear connector was checked with whoami: it is authenticated as Dana Reviewer (user-dana) in workspace example-test, which matches the lead identity recorded in CLAUDE.md. ... P1 (test/money-format.test.js check) approved and applied. Route B chosen; R1 (refunds.js formats through formatPrice) approved and applied; `npm test` passes.

**Agent:** code2b-code-review polish, run polish-20261202T101500Z-4f3a9c21, cycle 2: full success. Standards pass, Spec pass (P1, R1 present, nothing else), `npm test` 2/2 on the snapshot tree, hardening PASS. The finalization plan matches the dispositions.

**Developer:** Great. Continue.
