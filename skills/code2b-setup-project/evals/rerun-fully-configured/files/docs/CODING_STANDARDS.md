# Coding standards (orders-service)

- Money is integer cents; format it only through src/money.js.
- One Express router per resource in src/routes/ (ADR 0003).
- All SQL uses parameterized queries.
- Required checks: `npm test`.

## Integrations

Destination addresses only (isolated test values).

- Linear project: Orders Service (isolated test project); team: ORD
- Documentation-report Slack channel: #orders-service-docs; Canvas: "Orders Service docs issues"
