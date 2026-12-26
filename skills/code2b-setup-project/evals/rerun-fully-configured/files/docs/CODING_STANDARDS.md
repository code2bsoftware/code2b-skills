# Coding standards (orders-service)

- Money is integer cents; format it only through src/money.js.
- One Express router per resource in src/routes/ (ADR 0003).
- All SQL uses parameterized queries.
- Required checks: `npm test`.

## Project choices

Answers to the Project choices questions of docs/COMPANY_STANDARDS.md (appendix). An answer overrides the company default it answers; `default` means the company rule applies as written; `not used` means the project does not use that stack. Only a verified lead changes an answer, through code2b-polish.

- **Q1 Stacks:** Database, HTTP API (Node.js with Express; no Go, Python or Frontend).
- **Q2 Python version and tools:** not used.
- **Q3 Verification commands and paths:** not used (no Go or Python code); the required check is `npm test`.
- **Q4 Source layout:** not used (no Go or Python code); one router per resource in `src/routes/` (ADR 0003).
- **Q5 Python tests:** not used.
- **Q6 Domain models:** not used.
- **Q7 Enum and status values:** the existing schema's lowercase values (`open` in `orders.status`).
- **Q8 HTTP API:** the existing style: resources at the root (`/orders/:id`), no `/api` prefix, plain objects without an envelope, errors as `{ "error": "<code>" }`.
- **Q9 Database naming:** the existing schema's convention: `id` primary keys, unprefixed columns (`total_cents`, `status`).
- **Q10 Migrations:** numbered SQL files in `migrations/` (`001_orders.sql`); otherwise default.
- **Q11 Go file granularity:** not used.
- **Q12 Frontend:** not used.

## Integrations

Destination addresses only (isolated test values).

- Project name: Orders Service
- Linear project: Orders Service (isolated test project); ID: 0d6f2a8e-orders-service-test; URL: https://linear.app/example-test/project/orders-service-0d6f2a8e; team: ORD
- **PR Slack channel:** `#orders-prs` (`C0ORDERSPR1`)
- **PRBot:** Slack user `U0PRBOT001`
- **CodeRabbit MCP:** server coderabbit, repository example-test/orders-service

## Linear comment format

Workflow rule for every Linear comment a Code2B skill writes. It is not a coding rule: ticket review and the ticket docs gate never check a ticket against it.

### Shape

1. First line: the mention and the verdict.
2. One numbered item per issue: what the problem is and what must be done, in at most two sentences, with a reference (ADR, ticket or rule).
3. Last line: the action. A rewrite line (`Rewrite with code2b-tickets: rewrite <ticket ID>`) is always the last line.

### Length

- Up to 5 issues: at most 150 words.
- Every issue is listed. Each issue beyond 5 adds 30 words to the limit (7 issues: at most 210 words).

### Left out

These stay in the skill's terminal output, never in the comment:

- `pass` verdicts;
- Stage 2 risk grades;
- explanations of why something is not a problem;
- notes on what does not block.

### Repeat reports

- An issue already reported and still unresolved is not posted again in full.
- Post one line instead: `@<creator> Still unresolved: 1, 3 from <link to the earlier comment>.` The numbers are the items of that earlier comment.
- New issues use the full shape. A comment with new issues carries the "Still unresolved" line just before its last line.

### Example

```text
@alex Ticket blocked. Fix these before work starts:
1. ADR 0003 conflict: a 429 on the end-of-call webhook loses that Call's Case. Decide: exclude the webhook from rate limiting, or rely on Vapi retries plus the idempotent Case write.
2. Rate limit undefined: state what it counts (global, per IP, per call ID), the window, and env var names with defaults.
3. Check order: state that authentication runs before the rate limit.
4. Dependency: blocked by DEV-1021 (Middleware service skeleton), still in Backlog.
5. Glossary: use "Voice Agent", not "assistant".
Rewrite with code2b-tickets: rewrite DEV-1023
```
