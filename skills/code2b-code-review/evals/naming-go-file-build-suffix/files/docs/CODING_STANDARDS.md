# Coding standards (demo-shop)

- Money is integer cents (`int64`); never floats (ADR 0001).
- Every exported function has a unit test.
- Required checks: `test -z "$(gofmt -l .)"`, `go vet ./...` and `go test ./...` (full suite).

## Naming

- Function names are verb phrases: `ParseRow`, not `RowParser`.
- File names follow the COMPANY_STANDARDS Go "Files" section. Existing files keep their names until a ticket touches them.
- A test function is `Test` followed by the name of the function it tests.

## Mutation testing

No mutation profile is configured for this Go fixture.

Standing exclusion (approved by Eval Developer on 2026-11-20): all Go code in pricing/ and auth/. demo-shop is an isolated skill-validation fixture without an approved mutation tool, so mutation testing is not executed for it. Every hardening result shows this as a developer-approved deviation.

## Integrations

Destination addresses only (isolated test values).

- Linear project: Demo Shop (isolated test project); team: DEMO
