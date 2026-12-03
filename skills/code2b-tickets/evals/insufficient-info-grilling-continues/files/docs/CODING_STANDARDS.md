# Coding standards (call-intake)

- One Express router per resource in src/routes/, mounted in src/server.js.
- Configuration comes from environment variables, read only in src/config.js, each with a default there.
- All SQL uses parameterized queries.
- Error responses are JSON `{ "error": "<snake_case_code>" }`.
- Tests use node:test and stub `pool.query`; no database in tests.
- Required checks: `npm test`.

## Integrations

Destination addresses only (isolated test values).

- Project name: Call Intake
- Linear project: Call Intake (isolated test project); ID: 5c2e9b10-call-intake-test; URL: https://linear.app/example-test/project/call-intake-5c2e9b10; team: INT
