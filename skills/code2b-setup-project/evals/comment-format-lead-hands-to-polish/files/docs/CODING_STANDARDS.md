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
