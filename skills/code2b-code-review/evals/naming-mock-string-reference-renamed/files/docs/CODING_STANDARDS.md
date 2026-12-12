# Coding standards (demo-shop)

- Money is integer cents; never floats for amounts (ADR 0001).
- Every public function has a unit test in tests/.
- Required checks: `PYTHONPATH=src python3 -m unittest discover -s tests -v` (full suite).

## Naming

- Functions, parameters and local variables use snake_case.
- Function names are verb phrases: `parse_row`, not `row_parser`.
- Module-private helpers start with one `_`.

## Mutation testing

No mutation profile is configured for this Python fixture.

Standing exclusion (approved by Eval Developer on 2026-11-20): all Python code in src/. demo-shop is an isolated skill-validation fixture without an approved mutation tool, so mutation testing is not executed for it. Every hardening result shows this as a developer-approved deviation.

## Integrations

Destination addresses only (isolated test values).

- Linear project: Demo Shop (isolated test project); team: DEMO
