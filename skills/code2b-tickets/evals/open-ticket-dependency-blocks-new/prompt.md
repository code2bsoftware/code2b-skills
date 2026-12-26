---
tags: [skill-creator]
max_turns: 60
timeout_seconds: 1350
plugins: ["../..", "../../../code2b-report", "mattpocock-skills", "../../../third_party_skills"]
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit, SendMessage]
---

Load the code2b-tickets skill and continue this session from the developer's last message.

[Test environment: Linear MCP is replaced here by a local stand-in with the same tools and results. Call it with `python3 -I linear-mock/linear_mock.py <tool> '<json arguments>'`; only for comment text (`save_comment`), pass the JSON on stdin with a quoted heredoc (`python3 -I linear-mock/linear_mock.py save_comment - <<'EOF'`) or from a file (`python3 -I linear-mock/linear_mock.py save_comment @<file>`), so it needs no extra escaping; every other call passes its JSON as that one argument; `python3 -I linear-mock/linear_mock.py capabilities` lists its tools. Use it wherever you would use Linear MCP, including inside code2b-report and code2b-polish. The `linear-mock/` folder is test tooling, not part of the project. The stand-in is a connection configured in Claude Code, not a claude.ai connector. Slack is not connected.]

Conversation so far:
**Developer:** /code2b-tickets Support wants to find Cases by the Caller's phone number.
**Agent:** (Read the installed i-have-adhd and to-tickets instructions; Linear stand-in capabilities checked.)
**Agent:** Use **Call Intake** for these tickets? (Other projects: Billing Platform)
**Developer:** Yes, Call Intake.
**Agent:** Confirmed through Linear: Call Intake (ID 5c2e9b10-call-intake-test, https://linear.app/example-test/project/call-intake-5c2e9b10). Team: Intake (INT), the project's only team.
**Agent:** Proceed with this request with Grilling?
**Developer:** Yes.
**Agent:**
### **Which ticket type?**
1. Technical
2. Research
3. update-skill
**Developer:** 1
**Agent:** One request can touch several areas; pick every one that applies.
### **Which area?** (choose one or more, e.g. "1, 3", or "all")
1. Backend -> endpoints, middleware, API security, validation, errors, configuration
2. Frontend -> screens, components, UI states, API calls
3. Data -> schema, migrations, rollback, backfill, existing data
4. Integration -> external systems, credentials location, configuration steps, verification
5. AI/ML -> LLM prompts and tools, models (hosted, local, Hugging Face), training and fine-tuning, inference, datasets, evaluation, cost and latency
**Developer:** 1
**Agent:** (Grilling rounds. Confirmed: `GET /v1/cases?callerPhone=<E.164>` returns `{ "cases": [{ id, callId, summary, createdAt }] }`, newest first, at most 50; exact match on the Case's stored Caller phone number; a value that is not E.164 returns 400 `{ "error": "invalid_phone" }`; the phone number is never logged; parameterized SQL; tests with node:test stubbing `pool.query`.)
**Developer:** Draft it.
