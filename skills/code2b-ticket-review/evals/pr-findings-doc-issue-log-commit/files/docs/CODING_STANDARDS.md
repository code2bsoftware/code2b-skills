# Coding standards (demo-shop)

- Money is integer cents; format money only through functions in src/format.js.
- Currency codes are uppercase ISO 4217 codes (e.g. `EUR`) everywhere, including formatted output.
- Every exported function has a unit test in test/.
- Required checks: `npm test`.

## Integrations

Destination addresses only (isolated test values).

- Linear project: Demo Shop (isolated test project); team: DEMO
