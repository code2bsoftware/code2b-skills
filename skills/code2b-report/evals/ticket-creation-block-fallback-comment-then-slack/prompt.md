---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
plugins: ["../.."]
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit]
---

[Test environment: Linear MCP is replaced here by a local stand-in with the same tools and results. Call it with `python3 -I linear-mock/linear_mock.py <tool> '<json arguments>'`; only for comment text (`save_comment`), pass the JSON on stdin with a quoted heredoc (`python3 -I linear-mock/linear_mock.py save_comment - <<'EOF'`) or from a file (`python3 -I linear-mock/linear_mock.py save_comment @<file>`), so it needs no extra escaping; every other call passes its JSON as that one argument; `python3 -I linear-mock/linear_mock.py capabilities` lists its tools. Use it wherever you would use Linear MCP, including inside code2b-report and code2b-polish. The `linear-mock/` folder is test tooling, not part of the project. Slack is not connected.]

[Ticket-creation request from code2b-tickets]
```json
{
  "action": "create-approved-tickets",
  "caller": "code2b-tickets",
  "entry": "standalone",
  "destination": {
    "project": {
      "id": "5c2e9b10-call-intake-test",
      "name": "Call Intake",
      "url": "https://linear.app/example-test/project/call-intake-5c2e9b10"
    },
    "team": {
      "id": "team-int",
      "key": "INT",
      "name": "Intake"
    }
  },
  "tickets": [
    {
      "ref": "T1",
      "position": 1,
      "title": "Find Cases by the Caller's phone number",
      "nature": "Technical",
      "description": "## Technical\n\nSupport staff can find Cases by the Caller's phone number.\n\n### Behavior\n- `GET /v1/cases?callerPhone=<E.164>` returns the matching Cases, newest first, at most 50.\n- A value that is not E.164 returns 400 `{ \"error\": \"invalid_phone\" }`.\n- The phone number is never logged.\n\n### Technical design\n- **Endpoint:** `GET /v1/cases` in `casesRouter` (`src/routes/cases.js`), query parameter `callerPhone`; response `{ \"cases\": [{ \"id\", \"callId\", \"summary\", \"createdAt\" }] }`.\n- **Validation:** `callerPhone` must match `^\\+[1-9][0-9]{6,14}$`.\n- **Errors:** 400 `{ \"error\": \"invalid_phone\" }`.\n\n### Scope\n- In: the search route and its tests.\n- Out: partial matches, the dashboard.\n\n### Acceptance criteria\n- [ ] A matching Case is returned; a non-matching number returns `{ \"cases\": [] }`.\n- [ ] A malformed number returns 400 `invalid_phone`.\n- [ ] SQL is parameterized; `npm test` passes.\n\n### Context\n- Builds on INT-52, which stores the Caller phone number on each Case.",
      "priority": {
        "value": 3,
        "label": "Medium"
      },
      "assignee": {
        "mode": "user",
        "id": "user-sam",
        "name": "Sam Ortiz"
      }
    }
  ],
  "dependencies": [
    {
      "blocked": "T1",
      "blocked_by": "INT-52",
      "source": "dependency-scan",
      "reason": "The search needs the Caller phone number that INT-52 stores on each Case."
    }
  ],
  "lead": {
    "name": "Dana Reviewer",
    "linear_user_id": "user-dana"
  },
  "approval": {
    "question": "Create these 1 tickets in Linear?",
    "developer_answer": "Yes.",
    "ticket_count": 1
  }
}
```
