---
tags: [skill-creator]
max_turns: 60
timeout_seconds: 2250
plugins: ["../..", "../../../code2b-polish", "../../../code2b-report", "../../../code2b-code-review", "../../../code2b-visualize", "mattpocock-skills", "../../../third_party_skills"]
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit, SendMessage]
---

Load the code2b-setup-project skill and continue this session from the developer's last message.

[Test environment: Linear MCP is replaced here by a local stand-in with the same tools and results. Call it with `python3 -I linear-mock/linear_mock.py <tool> '<json arguments>'`; only for comment text (`save_comment`), pass the JSON on stdin with a quoted heredoc (`python3 -I linear-mock/linear_mock.py save_comment - <<'EOF'`) or from a file (`python3 -I linear-mock/linear_mock.py save_comment @<file>`), so it needs no extra escaping; every other call passes its JSON as that one argument; `python3 -I linear-mock/linear_mock.py capabilities` lists its tools. Use it wherever you would use Linear MCP, including inside code2b-report and code2b-polish. The `linear-mock/` folder is test tooling, not part of the project. The stand-in is a connection configured in Claude Code, not a claude.ai connector. Slack is not connected.]

Conversation so far:
**Developer:** Re-run code2b-setup-project on this repo.
**Agent:** (Setup re-run in this session. Required skills available.)
**Agent:** Re-verified and complete: docs/adr/, docs/GLOSSARY.md, docs/CODING_STANDARDS.md (Integrations: Orders Service, team ORD), docs/COMPANY_STANDARDS.md, the CLAUDE.md "Code2b workflow" section with the lead developer, .gitignore rules, log layout in docs/history/ and docs/retrospective/ (no legacy files), Linear MCP verified, Slack MCP verified. Optional items: mutation profiles declined; VS Code opener installed.
**Agent:** Lead identity: the Linear connector is authenticated as Dana Reviewer (user-dana) in workspace example-test, the account recorded in the CLAUDE.md `Lead identity:` line; Dana confirmed it is her account.
**Developer:** Good, I'm Dana. Finish the re-run.
