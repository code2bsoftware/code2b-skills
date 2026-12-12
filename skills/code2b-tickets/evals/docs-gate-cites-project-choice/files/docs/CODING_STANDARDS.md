# Coding standards (call-intake)

- One Express router per resource in src/routes/, mounted in src/server.js.
- Configuration comes from environment variables, read only in src/config.js, each with a default there.
- All SQL uses parameterized queries.
- Error responses are JSON `{ "error": "<snake_case_code>" }`.
- Tests use node:test and stub `pool.query`; no database in tests.
- Required checks: `npm test`.

## Project choices

Answers to the Project choices questions of docs/COMPANY_STANDARDS.md (appendix). An answer overrides the company default it answers; `default` means the company rule applies as written; `not used` means the project does not use that stack. Only a verified lead changes an answer, through code2b-polish.

- **Q1 Stacks:** Database, HTTP API (Node.js with Express; no Go, Python or Frontend).
- **Q2 Python version and tools:** not used.
- **Q3 Verification commands and paths:** not used (no Go or Python code); the required check is `npm test`.
- **Q4 Source layout:** not used (no Go or Python code); one router per resource in `src/routes/`.
- **Q5 Python tests:** not used.
- **Q6 Domain models:** not used.
- **Q7 Enum and status values:** default.
- **Q8 HTTP API:** app routes live under `/v1` (`/v1/cases`), never under `/api`; provider webhooks under `/webhooks/<event>` (`/webhooks/call-ended`); `kebab-case` segments; plain objects without an envelope; errors `{ "error": "<snake_case_code>" }`.
- **Q9 Database naming:** the existing schema's convention: `id` primary keys, unprefixed columns.
- **Q10 Migrations:** numbered SQL files in `migrations/`; otherwise default.
- **Q11 Go file granularity:** not used.
- **Q12 Frontend:** not used.

## Integrations

Destination addresses only (isolated test values).

- Project name: Call Intake
- Linear project: Call Intake (isolated test project); ID: 5c2e9b10-call-intake-test; URL: https://linear.app/example-test/project/call-intake-5c2e9b10; team: INT
