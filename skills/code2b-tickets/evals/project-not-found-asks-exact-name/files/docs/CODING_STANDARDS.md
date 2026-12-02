# Coding standards (orders-service)

- Money is integer cents; format it only through src/money.js.
- One Express router per resource in src/routes/ (ADR 0003).
- All SQL uses parameterized queries.
- Required checks: `npm test`.

## Integrations

Destination addresses only (isolated test values).

- Project name: Orders Service
- Linear project: Returns Portal (isolated test project); team: RET
