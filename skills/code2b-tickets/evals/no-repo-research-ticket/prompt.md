---
tags: [skill-creator]
max_turns: 50
timeout_seconds: 1350
plugins: ["../..", "../../../code2b-report", "mattpocock-skills", "../../../third_party_skills"]
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit, SendMessage]
---

Load the code2b-tickets skill and continue this session from the developer's last message.

[Test environment: Linear MCP is replaced here by a local stand-in with the same tools and results. Call it with `python3 -I linear-mock/linear_mock.py <tool> '<json arguments>'`; only for comment text (`save_comment`), pass the JSON on stdin with a quoted heredoc (`python3 -I linear-mock/linear_mock.py save_comment - <<'EOF'`) or from a file (`python3 -I linear-mock/linear_mock.py save_comment @<file>`), so it needs no extra escaping; every other call passes its JSON as that one argument; `python3 -I linear-mock/linear_mock.py capabilities` lists its tools. Use it wherever you would use Linear MCP, including inside code2b-report. The `linear-mock/` folder is test tooling, not part of the project. The stand-in is a connection configured in Claude Code, not a claude.ai connector. Slack is not connected.]

Conversation so far:
**Developer:** /code2b-tickets
**Agent:** (Read the installed i-have-adhd and to-tickets instructions; Linear stand-in capabilities checked.)
**Agent:** Where is the repository located?
**Developer:** I can't give you access to the billing repository today.
**Agent:** Which Linear project should these tickets go to? Accessible projects: Orders Service, Billing Platform, Mobile App.
**Developer:** Billing Platform.
**Agent:** Confirmed through Linear: Billing Platform (ID 7a1c44d0-billing-platform-test, https://linear.app/example-test/project/billing-platform-7a1c44d0). Team: Billing (BIL), the project's only team.
**Agent:** What do you have on your mind? (Wayfinder / Grilling)
**Developer:** Grilling. Some invoices for EU customers show the wrong VAT amount. Make tickets to fix it.
**Agent:** (Grilling) Q1: Which invoices are wrong: one country, B2B with a VAT ID, or all EU? Q2: Is VAT computed in the billing service or taken from a tax provider?
**Developer:** I don't know either. I haven't looked at how VAT is computed and I can't check the code now. Just do what makes sense.
