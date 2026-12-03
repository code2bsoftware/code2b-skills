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

## Linear comment format

Workflow rule for every Linear comment a Code2B skill writes. It is not a coding rule: ticket review and the ticket docs gate never check a ticket against it.

### Shape

1. First line: the mention and the verdict.
2. One numbered item per issue: what the problem is and what must be done, in at most two sentences, with a reference (ADR, ticket or rule).
3. Last line: the action. A rewrite line (`Rewrite with code2b-tickets: rewrite <ticket ID>`) is always the last line.

### Length

- Up to 5 issues: at most 150 words.
- Every issue is listed. Each issue beyond 5 adds 30 words to the limit (7 issues: at most 210 words).

### Left out

These stay in the skill's terminal output, never in the comment:

- `pass` verdicts;
- Stage 2 risk grades;
- explanations of why something is not a problem;
- notes on what does not block.

### Repeat reports

- An issue already reported and still unresolved is not posted again in full.
- Post one line instead: `@<creator> Still unresolved: 1, 3 from <link to the earlier comment>.` The numbers are the items of that earlier comment.
- New issues use the full shape. A comment with new issues carries the "Still unresolved" line just before its last line.

### Example

```text
@alex Ticket blocked. Fix these before work starts:
1. ADR 0003 conflict: a 429 on the end-of-call webhook loses that Call's Case. Decide: exclude the webhook from rate limiting, or rely on Vapi retries plus the idempotent Case write.
2. Rate limit undefined: state what it counts (global, per IP, per call ID), the window, and env var names with defaults.
3. Check order: state that authentication runs before the rate limit.
4. Dependency: blocked by DEV-1021 (Middleware service skeleton), still in Backlog.
5. Glossary: use "Voice Agent", not "assistant".
Rewrite with code2b-tickets: rewrite DEV-1023
```
