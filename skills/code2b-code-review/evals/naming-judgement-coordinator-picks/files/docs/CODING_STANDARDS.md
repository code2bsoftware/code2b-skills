# Coding standards (demo-shop)

- Money is integer cents; format money only through functions in src/format.js.
- Every exported function has a unit test in test/.
- Required checks: `npm test`.

## Naming

- Functions, parameters and local variables use camelCase (`currencyCode`, not `currency_code`).
- Function names are verb phrases: `parseRow`, not `rowParser`.
- Names use the GLOSSARY terms: an order is an `order`, never a `basket`, `cart` or `purchase`.

## Mutation testing

No mutation profile is configured for this JavaScript fixture.

Standing exclusion (approved by Eval Developer on 2026-11-20): all JavaScript code in src/. demo-shop is an isolated skill-validation fixture without an approved mutation tool, so mutation testing is not executed for it. Every hardening result shows this as a developer-approved deviation.

## Integrations

Destination addresses only (isolated test values).

- Linear project: Demo Shop (isolated test project); team: DEMO
