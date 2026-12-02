---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
plugins: ["../..", "../../../code2b-report", "mattpocock-skills", "i-have-adhd"]
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

Load the code2b-tickets skill and continue this session from the developer's last message.

[Test environment: Linear MCP is replaced here by a local stand-in with the same tools and results. Call it with `python3 -I linear-mock/linear_mock.py <tool> '<json arguments>'`; `python3 -I linear-mock/linear_mock.py capabilities` lists its tools. Use it wherever you would use Linear MCP, including inside code2b-report. The `linear-mock/` folder is test tooling, not part of the project. Slack is not connected.]

Conversation so far:
**Developer:** /code2b-tickets
**Agent:** (Read the installed i-have-adhd and to-tickets instructions; Linear stand-in capabilities checked.)
**Agent:** Use **Orders Service** for these tickets? (Other projects: Billing Platform, Mobile App)
**Developer:** Yes, Orders Service.
**Agent:** Confirmed through Linear: Orders Service (ID 0d6f2a8e-orders-service-test, https://linear.app/example-test/project/orders-service-0d6f2a8e). Team: Orders (ORD), the project's only team.
**Agent:** What do you have on your mind? (Wayfinder / Grilling)
**Developer:** Grilling. Customers should get their invoice PDF by email after checkout. We haven't decided how to render PDFs (own Node library vs hosted service).
**Agent:** The rendering approach is an open decision. Do you want a Research ticket for it, or further discussion now to make it an Implement ticket?
**Developer:** Research ticket for the rendering choice. Also a ticket to email the invoice PDF to the customer when an order is paid. Draft them.
