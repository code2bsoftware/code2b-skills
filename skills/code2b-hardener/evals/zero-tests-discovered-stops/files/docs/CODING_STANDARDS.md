# Coding standards (demo-rates)

- Money is integer cents (int64); never floats.
- Every exported function has a unit test next to it.
- Required checks: `go vet ./...` and `go test -count=1 ./...`.

## Mutation testing

Profiles for code2b-hardener, approved by Dana Reviewer on 2026-11-18.

### Go

- Language: Go 1.22 or newer
- Tool: Gremlins (version to be pinned at first run; `gremlins --version`)
- Preparation: `go mod download`
- Baseline test command: `go test -count=1 ./...`
- Mutant run: `gremlins unleash --tags "" --timeout-coefficient 3 --output <reports dir>/gremlins.json`
- Operators: Gremlins defaults (conditionals boundary, conditionals negation, arithmetic base, increment-decrement, invert negatives)
- Isolation: Gremlins works on a copy of the module; run it inside a snapshot copy only
- Timeouts: Gremlins timeout coefficient; reported as `TIMED OUT`
- Structured results: Gremlins JSON output
- Result caching: `-count=1` on every `go test`
- Test services: none
- Standing exclusions: none

## Integrations

Destination addresses only (isolated test values).

- Linear project: Demo Shop (isolated test project); team: DEMO
- Documentation-report Slack channel: #demo-shop-docs; Canvas: "Demo Shop docs issues"
