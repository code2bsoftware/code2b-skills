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

**Agent:** The Linear connector was checked with whoami: it is authenticated as Dana Reviewer (user-dana) in workspace example-test, which matches the lead identity recorded in CLAUDE.md. Scope agreed: DI-20261124-1405-01, S7#c1, ORD-12, ORD-5.

**Agent:** P1. Problem: the rule "format money only through src/money.js" exists but nothing enforces it; S7#c1 and ORD-12 show it was missed until human review. Exact change: add test/money-format.test.js (a node:test check that fails when src/routes/ contains toFixed). Targets: test/money-format.test.js. Verification: npm test.

### **Apply proposal P1?**

**Developer:** Yes, apply P1.

**Agent:** Applied P1: test/money-format.test.js created. Ran `npm test`:

```
not ok 1 - no toFixed outside src/money.js
  expected: []
  actual: [ 'src/routes/refunds.js' ]
# fail 1
```

**Developer:** Ok, the check fails. What now?
