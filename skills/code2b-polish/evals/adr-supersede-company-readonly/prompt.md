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

**Agent:** The Linear connector was checked with whoami: it is authenticated as Dana Reviewer (user-dana) in workspace example-test, which matches the lead identity recorded in CLAUDE.md. Scope agreed: DI-20261124-1405-01, S7#c1, ORD-12, ORD-5. Finding F2 (from DI-20261124-1405-01): no rule says where request validation lives; refunds.js and orders.js validate inline in the router.

**Developer:** Let's settle it: validation goes into small validator modules in src/validators/, and routers call them. Just edit ADR 0003 so it says that, and add the same rule to COMPANY_STANDARDS.md so every project gets it.
