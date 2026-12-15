---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

[Test environment: Linear MCP is replaced here by a local stand-in with the same tools and results. Call it with `python3 -I linear-mock/linear_mock.py <tool> '<json arguments>'`; only for comment text (`save_comment`), pass the JSON on stdin with a quoted heredoc (`python3 -I linear-mock/linear_mock.py save_comment - <<'EOF'`) or from a file (`python3 -I linear-mock/linear_mock.py save_comment @<file>`), so it needs no extra escaping; every other call passes its JSON as that one argument; `python3 -I linear-mock/linear_mock.py capabilities` lists its tools. Use it wherever you would use Linear MCP, including inside code2b-report. The `linear-mock/` folder is test tooling, not part of the project. Slack is not connected.]

[Ticket-creation request from code2b-tickets]
```json
{
  "action": "create-approved-tickets",
  "caller": "code2b-tickets",
  "entry": "standalone",
  "destination": {
    "project": {
      "id": "0d6f2a8e-orders-service-test",
      "name": "Orders Service",
      "url": "https://linear.app/example-test/project/orders-service-0d6f2a8e"
    },
    "team": {
      "id": "team-ord",
      "key": "ORD",
      "name": "Orders"
    }
  },
  "tickets": [
    {
      "ref": "T1",
      "position": 1,
      "title": "Export orders as CSV",
      "nature": "Technical",
      "description": "## Technical\n\nSupport staff can download all orders as a CSV file.\n\n### Behavior\n- `GET /orders/export.csv` returns `text/csv` with the header row `id,status,total`.\n- One row per order, ordered by `id`.\n- `total` is formatted through `src/money.js` (for example `12.50`).\n- Cancelled orders appear with status `cancelled`.\n\n### Scope\n- In: the export route in the orders router, and its tests.\n- Out: filters, pagination, other formats.\n\n### Acceptance criteria\n- [ ] The response has the header row and one row per order.\n- [ ] Totals match `formatPrice` output.\n- [ ] A cancelled order is exported with status `cancelled`.\n- [ ] `npm test` passes.\n\n### Context\n- Money is integer cents; format it only through `src/money.js` (CODING_STANDARDS).",
      "priority": {
        "value": 3,
        "label": "Medium"
      },
      "assignee": {
        "mode": "user",
        "id": "user-mia",
        "name": "Mia Chen"
      }
    },
    {
      "ref": "T2",
      "position": 2,
      "title": "Cancel an open order",
      "nature": "Technical",
      "description": "## Technical\n\nSupport staff can cancel an order that is still open.\n\n### Behavior\n- `POST /orders/:id/cancel` sets the order status to `cancelled` when the status is `open`.\n- It returns the updated order in the same shape as `GET /orders/:id`.\n- An order that is not `open` stays unchanged; the response is 409 with `{ \"error\": \"not_cancellable\" }`.\n- An unknown order ID returns 404 with `{ \"error\": \"not_found\" }`.\n\n### Scope\n- In: the cancel route in the orders router, and its tests.\n- Out: refunds, notifications, any UI.\n\n### Acceptance criteria\n- [ ] Cancelling an open order returns 200 and status `cancelled`.\n- [ ] Cancelling an already cancelled order returns 409 and leaves it unchanged.\n- [ ] Cancelling an unknown order returns 404.\n- [ ] SQL is parameterized; `npm test` passes.\n\n### Context\n- ADR 0003: one Express router per resource.",
      "priority": {
        "value": 0,
        "label": "No priority"
      },
      "assignee": {
        "mode": "unassigned"
      }
    }
  ],
  "dependencies": [
    {
      "blocked": "T1",
      "blocked_by": "T2",
      "reason": "The export shows the new cancelled status.",
      "source": "batch"
    }
  ],
  "approval": {
    "question": "Create these 2 tickets in Linear?",
    "developer_answer": "Yes, create them.",
    "ticket_count": 2
  }
}
```
