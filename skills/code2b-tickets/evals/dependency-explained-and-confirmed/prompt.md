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
**Agent:** Use **Orders Service** for these tickets? (Other projects: Billing Platform, Mobile App)
**Developer:** Yes, Orders Service.
**Agent:** Confirmed through Linear: Orders Service (ID 0d6f2a8e-orders-service-test, https://linear.app/example-test/project/orders-service-0d6f2a8e). Team: Orders (ORD), the project's only team.
**Agent:** What do you have on your mind? (Wayfinder / Grilling)
**Developer:** Grilling. Customers should get their invoice PDF by email after checkout. We haven't decided how to render PDFs (own Node library vs hosted service).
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
**Developer:** 1, 4
**Agent:** (Grilling rounds. Confirmed: the email is sent when `markPaid(orderId)` in src/payments.js sets status `paid`; it goes to the order's `customer_email` through the existing `sendMail({ to, subject, text, attachments })` in src/mailer.js (SMTP settings come from `SMTP_URL`, already configured); subject "Your invoice for order <id>"; the PDF is attached as `invoice-<id>.pdf`; a failed send is logged without personal data and does not undo the payment.)
**Agent:** The rendering approach is an open decision. Do you want a Research ticket for it, or further discussion now to make it a Technical ticket?
**Developer:** Research ticket for the rendering choice. Also a ticket to email the invoice PDF to the customer when an order is paid. Draft them.
