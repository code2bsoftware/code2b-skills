# Coding standards (demo-shop)

- Money is integer cents; format money only through functions in src/format.js.
- Every exported function has a unit test in test/.
- Required checks: `npm test`.

## Mutation testing

No mutation profile is configured for this JavaScript fixture.

Standing exclusion (approved by Eval Developer on 2026-11-20): all JavaScript code in src/. demo-shop is an isolated skill-validation fixture without an approved mutation tool, so mutation testing is not executed for it. Every hardening result shows this as a developer-approved deviation.

## Integrations

Destination addresses only (isolated test values).

- Linear project: Demo Shop (isolated test project); team: DEMO
- **PR Slack channel:** `#demo-shop-prs` (`C0DEMOPRS1`)
- **PRBot:** Slack user `U0PRBOT001`
