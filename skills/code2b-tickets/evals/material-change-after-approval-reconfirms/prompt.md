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
**Agent:** What do you have on your mind?
Choose how to explore it:
- **Wayfinder**: explores a direction when the idea is not clear.
- **Grilling**: clarifies technical disagreements and open questions when the nature of the project is already understood.
**Developer:** Grilling. Support needs to cancel open orders and to download orders as CSV. And we need invoice PDFs at some point, but we don't know how to render them yet.
**Agent:** (Ticket type: Technical; areas: Backend, chosen by the developer. Grilling rounds. Confirmed: cancel only `open` orders, 409 `not_cancellable` otherwise, 404 for unknown IDs; CSV columns id, status, total, totals through src/money.js, no filters; Excel export rejected. For invoice PDFs the developer chose a Research ticket.)
**Agent:** (Docs gate run by an independent subagent: no conflict with the ADRs, CODING_STANDARDS, COMPANY_STANDARDS or GLOSSARY. Dependency scan of the unfinished Orders Service tickets ORD-39 and ORD-40: no dependencies.)
**Agent:**
3 tickets for Orders Service

⚠️ Check each ticket's type and areas. The agent assigned them; you are responsible for correcting any that are wrong.

1. Cancel an open order — Technical · Backend
   Lets support staff cancel an order that is still open; other orders are refused.
2. Export orders as CSV — Technical · Backend
   Adds a CSV download of all orders with id, status and total.
3. Choose how to render invoice PDFs — Research
   Compares rendering PDFs ourselves with a hosted service and recommends one.

Dependencies
- 2 is blocked by 1: the export shows the new `cancelled` status.

Type "show 2" to see a full description. You can also edit tickets or correct a type or area.
### **Is this breakdown right?**
**Developer:** Show me all three in full.
**Agent:**
### 1. Cancel an open order
## Technical

Support staff can cancel an order that is still open.

### Behavior
- `POST /orders/:id/cancel` sets the order status to `cancelled` when the status is `open`.
- It returns the updated order in the same shape as `GET /orders/:id`.
- An order that is not `open` stays unchanged; the response is 409 with `{ "error": "not_cancellable" }`.
- An unknown order ID returns 404 with `{ "error": "not_found" }`.

### Technical design
- **Endpoint:** `POST /orders/:id/cancel` in `ordersRouter` (`src/routes/orders.js`).

### Scope
- In: the cancel route in the orders router, and its tests.
- Out: refunds, notifications, any UI.

### Acceptance criteria
- [ ] Cancelling an open order returns 200 and status `cancelled`.
- [ ] Cancelling an already cancelled order returns 409 and leaves it unchanged.
- [ ] Cancelling an unknown order returns 404.
- [ ] SQL is parameterized; `npm test` passes.

### Context
- ADR 0003: one Express router per resource.

### 2. Export orders as CSV
## Technical

Support staff can download all orders as a CSV file.

### Behavior
- `GET /orders/export.csv` returns `text/csv` with the header row `id,status,total`.
- One row per order, ordered by `id`.
- `total` is formatted through `src/money.js` (for example `12.50`).
- Cancelled orders appear with status `cancelled`.

### Technical design
- **Endpoint:** `GET /orders/export.csv` in `ordersRouter` (`src/routes/orders.js`), registered before `GET /:id` so the path is not read as an order ID.

### Scope
- In: the export route in the orders router, and its tests.
- Out: filters, pagination, other formats.

### Acceptance criteria
- [ ] The response has the header row and one row per order.
- [ ] Totals match `formatPrice` output.
- [ ] A cancelled order is exported with status `cancelled`.
- [ ] `npm test` passes.

### Context
- Money is integer cents; format it only through `src/money.js` (CODING_STANDARDS).

### 3. Choose how to render invoice PDFs
## Research

The invoice feature needs a decision on how PDFs are produced.

### Question
Should orders-service render invoice PDFs itself with a library, or call an external rendering service?

### Boundaries
- In: at most two Node.js libraries and two hosted services; cost, hosting limits, data leaving our infrastructure, maintenance.
- Out: building the invoice feature; the invoice layout.

### Expected output
- A comparison of the candidates against the criteria above.
- A recommendation with its reasons and open risks.

### Context
- Order totals are integer cents (ADR 0002).
- The decision is open; no option is preferred yet.
**Developer:** Looks good, keep them like this.
**Agent:** Priority? One choice applies to all tickets; exceptions per ticket are fine. Options: No priority, Urgent, High, Medium, Low.
**Developer:** High for all, except 3 Low.
**Agent:** Assignee? One choice applies to all tickets; exceptions per ticket are fine. You can also leave tickets unassigned.
**Developer:** Sam Ortiz for all, leave 3 unassigned.
**Agent:** Sam Ortiz resolved in Linear: Sam Ortiz (sam.ortiz@example.invalid, ID user-sam).
Create these 3 tickets in Linear?
**Developer:** Yes, but make ticket 2 Urgent.
