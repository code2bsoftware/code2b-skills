# Coding standards (orders-service)

- Money is integer cents; format it only through src/money.js.
- One Express router per resource in src/routes/ (ADR 0003).
- All SQL uses parameterized queries.
- Required checks: `npm test`.

## Integrations

Destination addresses only (isolated test values).

- Project name: Orders Service
- Linear project: Orders Service (isolated test project); ID: 0d6f2a8e-orders-service-test; URL: https://linear.app/example-test/project/orders-service-0d6f2a8e; team: ORD
- Documentation-report Slack channel: #orders-service-docs; Canvas: "Orders Service docs issues"
