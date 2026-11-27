# Code2b Engineering Standard

Company-wide rules for writing code at Code2b. Every repository keeps this file at its root. AI coding agents and human engineers follow it when writing backend code, database schema, HTTP APIs, frontend code, and Git history.

Source: https://dev.code2b.co/local/engineering/naming-conventions

## How agents use this file

1. Read this file and `CODING_STANDARDS.md` (if present) before writing or changing code.
2. This file is the company-wide baseline. `CODING_STANDARDS.md` holds repo-specific rules. If they conflict, follow `CODING_STANDARDS.md` for that repo.
3. If neither file covers a case, copy the pattern already used in the repo. If the repo has no pattern, follow the reference implementation: enrichabl (`backend/database/schema.sql`, `services/enrichment-service/`).
4. Before finishing, go through the [checklist](#checklist-before-opening-a-pr) at the end of this file.

## General principles

- **Be explicit, not clever.** A name should explain what the thing is.
- **One concept, one name.** Do not call the same entity `user`, `profile`, and `account` in different layers unless they really are different domain objects.
- **Match the layer.** Database names use `snake_case`. Exported Go identifiers use `PascalCase`. JSON field names match what the consumer expects (usually `snake_case` for REST).
- **Prefix database columns with the entity.** Every column carries its table's entity name, so joins never have an unclear `status` or `created_at`.
- **Verify before you ship.** Run `go build ./...`, `go vet ./...`, and `gofmt` on Go changes. Run the commands in [Python → Verification](#verification) on Python changes. Migrations must be idempotent and run inside a transaction.

## Database

### Tables

| Rule | Example |
|---|---|
| Plural nouns | `users`, `orders`, `enrichment_jobs` |
| Lowercase `snake_case` | `credit_wallets`, `api_keys` |
| Junction and child tables name both sides | `enrichment_job_leads`, `pipeline_leads` |

```sql
CREATE TABLE IF NOT EXISTS enrichment_jobs (
    enrichment_job_id         UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    enrichment_job_user_id    UUID NOT NULL REFERENCES profiles(profile_id),
    enrichment_job_status     TEXT NOT NULL DEFAULT 'PENDING',
    enrichment_job_created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    enrichment_job_updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
```

### Columns

| Kind | Pattern |
|---|---|
| Primary key | `{entity}_id` |
| Foreign key | `{entity}_{referenced_entity}_id` |
| Timestamps | `{entity}_created_at`, `{entity}_updated_at` |
| Status / type enums | `{entity}_status`, `{entity}_type` |
| Booleans | `{entity}_is_active`, `{entity}_has_email` |
| Counts / amounts | `{entity}_credit_balance`, `{entity}_retry_count` |

Child tables keep the full prefix: `enrichment_job_lead_status`, never a bare `status`.

### Enums and status values

Use `SCREAMING_SNAKE_CASE` string constants, both in the database and in Go:

```go
const (
    EnrichmentStatusPending    = "PENDING"
    EnrichmentStatusInProgress = "IN_PROGRESS"
    EnrichmentStatusCompleted  = "COMPLETED"
    EnrichmentStatusFailed     = "FAILED"
)
```

Store the machine value in the database, never a display label. The UI formats it for people.

### Indexes and constraints

| Type | Pattern | Example |
|---|---|---|
| Index | `idx_{table}_{columns}` | `idx_enrichment_jobs_user_id` |
| Unique | `uq_{table}_{columns}` | `uq_api_keys_key_hash` |
| Check | `chk_{table}_{rule}` | `chk_service_pricing_unit_check` |
| Foreign key | `{table}_{column}_fkey` | Postgres default name is fine |

### Migrations

- File name: `migration-X.Y.Z.sql`, or numbered `001_create_users.sql` for new services.
- Always wrap the migration in `BEGIN; ... COMMIT;`.
- Use idempotent DDL: `CREATE TABLE IF NOT EXISTS`, `ADD COLUMN IF NOT EXISTS`.
- Bump the project version table if the repo has one.
- Update the consolidated `schema.sql` after every migration.
- Migrations are applied by hand with `psql`. Do not add auto-migration runners that run against production.

## Go

### Packages and directories

Use DDD with hexagonal architecture:

| Layer | Role | Example path |
|---|---|---|
| Entry | `main` only wires dependencies | `cmd/api/main.go` |
| Inbound | HTTP/gRPC handlers, middleware | `internal/inbound/http/handler/` |
| Domain | Models, services, repository ports (interfaces) | `internal/domain/user/` |
| Outbound | DB, cache, external APIs, adapters | `internal/outbound/repository/` |

- Package names are lowercase, one word, no underscores.
- Directory names match the package name: lowercase, no underscores. Join several words (`aicolumntemplate/` holds `package aicolumntemplate`). Prefer one word when possible.
- Repository interfaces live in `domain/`. Their implementations live in `outbound/`.
- Handlers never import SQL drivers or run raw SQL.

### Files

| Rule | Example |
|---|---|
| One main exported function per file in handler and usecase layers | `startenrichment.go`, `getjobbyid.go` |
| File name is all lowercase, no separators, and matches the main symbol | `personaltokenauth.go` |
| Underscores only for Go's special suffixes: `_test`, and `_{GOOS}` / `_{GOARCH}` build files | `service_test.go`, `signal_linux.go` |
| Tests sit next to the source file | `service_test.go` |
| No `utils.go` catch-all files | Split by domain, or delete |

Why no underscores: Go treats `_linux`, `_amd64`, `_js` and similar suffixes as build constraints, so `handler_js.go` would silently build only for `GOOS=js`. Lowercase-only names also avoid Git rename problems on case-insensitive file systems (macOS, Windows).

### Functions and methods

| Kind | Style | Example |
|---|---|---|
| Exported | `PascalCase` verb phrase | `StartEnrichment`, `GetUserByID`, `ValidateSubmission` |
| Unexported | `camelCase` verb phrase | `preflightCheck`, `mapRowToLead` |
| Constructors | `New` or `NewThing` | `NewPostgresRepository`, `NewHandler` |
| Interfaces (ports) | Noun or `-er` suffix | `UserRepository`, `EmailSender` |
| Errors | `Err` + `PascalCase` | `ErrNotFound`, `ErrPipelineAccessDenied` |

Receivers are short and the same throughout a file: `s *Service`, `h *Handler`, `r *Repository`.

### Structs and types

```go
// Domain model: mirrors the DB when persisted
type EnrichmentJob struct {
    ID        uuid.UUID `json:"enrichment_job_id"`
    UserID    uuid.UUID `json:"enrichment_job_user_id"`
    Status    string    `json:"enrichment_job_status"`
    CreatedAt time.Time `json:"enrichment_job_created_at"`
}

// Request DTO: shorter JSON tags, no table prefix
type StartEnrichmentRequest struct {
    PipelineID     uuid.UUID   `json:"pipeline_id"`
    LeadIDs        []uuid.UUID `json:"lead_ids"`
    EnrichmentType string      `json:"enrichment_type"`
}
```

Persisted models use the DB column names as JSON tags. Request and response DTOs use shorter, API-friendly names.

### Context and errors

- `context.Context` is the first parameter of anything that does I/O.
- Wrap errors with context: `fmt.Errorf("get user %s: %w", id, err)`.
- Services return domain errors. Only handlers translate them to HTTP status codes.
- Do not log an error and also return it, unless the log adds information.

### References and deliberate deviations

When this file does not cover a Go case, follow these sources, in this order:

1. [Effective Go](https://go.dev/doc/effective_go) and [Go Code Review Comments](https://go.dev/wiki/CodeReviewComments)
2. [Google Go Style Guide](https://google.github.io/styleguide/go/guide), including [Style Decisions](https://google.github.io/styleguide/go/decisions)
3. [100 Go Mistakes](https://github.com/teivah/100-go-mistakes/) for common bugs to avoid

This file wins over all of them. Code2b deliberately differs from the Google guide in two places. Do not "fix" these:

- **`Get` prefix is allowed.** Google drops it (`UserByID`); Code2b keeps `GetUserByID`, `GetJob`.
- **One main exported function per file** in handler and usecase layers. Google has no such rule and warns against many tiny files; Code2b keeps it so agents and people find code by file name.

## Python

> Local addition, not part of the company source. Keep this section when syncing from the site.

Python 3.12+. Same architecture as Go: entry, inbound, domain, outbound. Ports live in
`domain/`, adapters in `outbound/`, and dependencies point inward. Only the naming changes.

### Tooling

Available choices. Each repo's skills pick what it uses; when a repo uses one, the rule
next to it applies.

| Tool | Used for | Verify command |
|---|---|---|
| **uv** | Environments, dependencies, lockfile | `uv sync --frozen`, `uv lock --check` |
| **ruff** | Formatting and linting | `uv run ruff format --check .`, `uv run ruff check .` |
| **mypy (strict)** | Type checking | `uv run mypy --strict src` |
| **pytest** | Tests | `uv run pytest -q` |
| **pydantic** | Request/response DTOs and config validation, at the edges only | covered by mypy + pytest |

Minimum `pyproject.toml` settings when ruff and mypy are used:

```toml
[tool.ruff]
line-length = 100
target-version = "py312"

[tool.ruff.lint]
select = ["E", "F", "W", "I", "N", "B", "UP", "SIM", "RET", "TID", "ASYNC", "PT"]

[tool.mypy]
strict = true
plugins = ["pydantic.mypy"]
```

### Naming

| Thing | Rule | Example |
|---|---|---|
| Packages and modules | lowercase `snake_case`, short, one concept. No `utils.py`, `helpers.py`, `common.py`. | `job_runner.py` |
| Functions and methods | `snake_case` verb phrases. Module-private names start with `_`. | `start_job()`, `_parse_row()` |
| Variables and parameters | `snake_case`, full words. | `job_id`, not `jid` |
| Classes | `PascalCase` nouns. | `JobService` |
| Ports (interfaces) | `typing.Protocol`, named as a noun or `-er`. No `I` prefix, no `Abstract` prefix. | `JobRepository`, `Notifier` |
| Adapters | Technology + port name. | `PostgresJobRepository` |
| Constants | `SCREAMING_SNAKE_CASE`, module level, typed with `Final`. No magic numbers. | `MAX_PAGES: Final = 50` |
| Enums | `StrEnum`. Members **and** values are `SCREAMING_SNAKE_CASE` machine values, the same strings as the DB and Go. | `RUNNING = "RUNNING"` |
| Exceptions | `PascalCase` ending in `Error` (Go's `ErrX`). | `JobNotFoundError` |
| Tests | `test_` + a sentence stating the rule. | `test_a_finished_job_cannot_be_started_again` |

Construction follows Go's `New`/`NewThing`: dependencies go in through `__init__`
(constructor injection, no module-level globals or singletons). An alternative way to
build an object is a `@classmethod` named `from_<source>`, e.g. `Job.from_row(row)`.

Verify: `uv run ruff check .` (the `N` rules catch most naming errors).

### Layout

```
src/<service>/
  main.py                                  # entry: wiring only (Go: cmd/api/main.go)
  config/config.py                         # env loading + validation, fails fast at startup
  inbound/
    http/router.py                         # route registration + global middleware
    http/middleware/request_id.py          # cross-cutting HTTP concerns
    http/handler/job.py                    # parse request, call service, write response
    http/dto/job.py                        # pydantic request/response models
  domain/
    job/model.py                           # entities, value objects, status enums, domain errors
    job/repository.py                      # the port: a Protocol, no implementation
    job/service.py                         # business rules and domain-level transactions
  outbound/
    db/postgres.py                         # connection pool + health check
    cache/redis.py                         # cache client
    repository/job_repository.py           # implements domain/job/repository.py
    external/payment.py                    # third-party API clients
migrations/001_create_jobs.sql             # same migration rules as Go
tests/
  domain/job/test_service.py               # mirrors src/<service>/
pyproject.toml
uv.lock
```

- **Dependency rules (same as Go).** `domain/` imports nothing from `inbound/`,
  `outbound/`, web frameworks, DB drivers, Redis or HTTP clients. `inbound/` imports only
  `domain/` plus its framework. `outbound/` imports `domain/` to implement its ports and
  return domain types. `main.py` imports everything and passes concrete adapters into
  constructors.
- **One primary function per file in handler and service layers** where the layer would
  otherwise grow past one screen; the file is named after that function in `snake_case`.
- **Tests mirror the source tree under `tests/`** rather than sitting beside the source.
  Python packaging ships whatever is inside `src/`, and pytest's discovery is built around
  `tests/`; the mirror keeps the "find the test next to the code" property of the Go rule.
- **Handlers never import a DB driver** (`psycopg`, `asyncpg`, `sqlalchemy`) or run SQL.
  SQL lives in `outbound/repository/` or in `.sql` files that module loads.

Verify the dependency rule (Go uses `go list -deps`):

```bash
! grep -rnE '^[[:space:]]*(from|import) (fastapi|starlette|flask|psycopg|asyncpg|sqlalchemy|redis|httpx|requests|pydantic)([^a-z_]|$)|^[[:space:]]*from [.a-z_]*(inbound|outbound)([^a-z_]|$)' src/*/domain
! grep -rnE '^[[:space:]]*(from|import) (psycopg|asyncpg|sqlalchemy)([^a-z_]|$)' src/*/inbound
```

Both commands print nothing and exit 0 when the layers are clean.

### Models

- **Domain models** are frozen dataclasses in `domain/<entity>/model.py`:
  `@dataclass(frozen=True, slots=True)`. Plain stdlib, so the domain does not depend on
  pydantic. Status fields use the entity's `StrEnum`, never a bare `str`.
- **Persisted models mirror DB column names**, like Go's JSON tags. The row-to-model mapping
  lives in the outbound repository (`Job.from_row(row)` or a mapper function there), and any
  serialized form of a persisted model uses the column names: `job_id`, `job_status`,
  `job_created_at`.
- **Request/response DTOs** are pydantic models in `inbound/http/dto/`, with shorter,
  API-friendly `snake_case` field names without the table prefix (`id`, `status`,
  `created_at`). Handlers convert DTO ↔ domain model explicitly; a DTO never reaches
  `domain/`, and a domain model is never returned as the response body.
- **Request DTOs reject unknown fields**: `model_config = ConfigDict(extra="forbid")`.
  **Models of third-party responses ignore unknown fields** (`extra="ignore"`) but fail on a
  missing or wrong-typed field they read, so a provider adding a field does not break us.
- **"Maybe" results are explicit**: return `Job | None`, never an empty object that looks
  like data.

Verify: `uv run mypy --strict src`.

### Errors and I/O

- **Exception hierarchy per service**: one base `DomainError` in the domain, specific
  errors subclass it (`JobNotFoundError(DomainError)`). Classify by what the caller should
  do when it matters (retry, do not retry, wait, invalid input).
- **Wrap with context and keep the cause**: `raise JobStartError(f"start job {job_id}") from err`.
  Never re-raise with only the message (`raise X(str(err))`), because the cause is lost.
- **Services raise domain errors; handlers alone map them to HTTP status**, through one
  exception handler registered in `inbound/http/router.py`. `domain/` never raises
  `HTTPException`.
- **Don't log and re-raise the same error.** Catch only at a boundary (handler, worker
  loop, job runner), and there either log it or turn it into a response or outcome.
- **No bare `except:` and no `except Exception: pass`.** A broad catch is allowed only at a
  boundary, and it logs with `log.exception(...)` plus ids.
- **Error messages never contain secrets or raw third-party bodies.** Log metadata:
  operation, status code, exception class, ids.

**Async rules** (Go's "`context.Context` first for I/O"):

- Pick one model per service and keep it end to end. HTTP APIs and scrapers are async
  (`async def` handlers, `httpx.AsyncClient`, async DB driver). CLIs, batch jobs and ML
  workers may be sync.
- Every I/O function is `async def` in an async service. Pure domain logic with no I/O
  stays plain `def`.
- No blocking calls inside `async def`: no `requests`, `time.sleep`, sync DB drivers or
  large file reads. Wrap unavoidable blocking or CPU work in `await asyncio.to_thread(...)`.
- Every network call has a timeout: set on the client, or `async with asyncio.timeout(s)`.
- Concurrent work uses `asyncio.TaskGroup`. No fire-and-forget `asyncio.create_task(...)`
  whose task reference is dropped.
- Clients (`httpx.AsyncClient`, DB pools) are created once in `main.py`, injected, and
  closed on shutdown. Never one client per request.

Verify: `uv run ruff check .` (`ASYNC`, `B`, `TID` rules) and `uv run mypy --strict src`.

### Verification

An agent runs these from the repo root before finishing, and all must pass:

```bash
uv sync --frozen
uv run ruff format --check .
uv run ruff check .
uv run mypy --strict src
uv run pytest -q
uv lock --check
```

Plus the two layer-rule `grep` commands under **Layout**. If a repo does not use one of
these tools, its skill says so and the step is skipped. Don't silence a failing check
(`# type: ignore`, `# noqa`, `--no-verify`) without a comment naming the reason.

## Architecture decision guide

Applies to Go and Python. Each line is the rule and the reason. Longer arguments go in
`docs/adr/NNNN-title.md`.

**Shape of the system**

- **One service with domain folders over separate services**, until there is a concrete
  reason (independent scaling, separate release cadence, different SLA or data residency,
  fault isolation). Early splitting adds latency, distributed transactions and deploy work.
- **Go for long-running services, concurrency and HTTP-heavy scraping; Python for ML, OCR,
  LLM pipelines, Playwright and scripts.** Each language is used where its ecosystem is
  strongest, and the two talk over HTTP or a queue, not shared code.
- **Python async over sync when the service is I/O-bound and concurrent (APIs, scrapers);
  sync for CLIs, batch and ML.** Async only pays off when there is waiting to overlap.

**Work and state**

- **A direct HTTP call when the caller needs the answer now and it fits in a timeout; a
  queue when the work can outlive the request, must retry, or can run twice.** A queue
  gives redelivery and backpressure, which a request cannot.
- **Separate queues for user-triggered and scheduled work, each with a dead-letter queue.**
  A scheduled backlog must never starve a click, and a dead message must still end `FAILED`.
- **A persisted state row for every unit of work that runs, over in-memory status.** A crash
  or redeploy must leave a record that a sweeper can finish.
- **Postgres as the source of truth, Redis only for cache and rate limits.** Anything in
  Redis must be safe to lose.
- **"No data" and "try later" are their own outcomes (`SUCCESS_NO_DATA`, `WAITING`), not
  success or failure.** Folding them in hides real failures and causes false retries.
- **Retry on the next scheduled tick over an in-process retry loop, when there is a
  schedule.** One retry path is easier to reason about than two.

**Code boundaries**

- **Define a port (Go interface, Python `Protocol`) only where the domain needs I/O.** A
  port with one in-process implementation and no I/O is indirection with no payoff.
- **A registry of adapters over `if provider == ...` chains, from the second provider on.**
  Adding a provider then touches one adapter, not every caller.
- **SQL in `.sql` files or one repository module (sqlc/pgx in Go; psycopg or SQLAlchemy Core
  in Python) over an ORM.** It matches our hand-applied migrations and `schema.sql`, and the
  query stays readable in review.
- **pydantic at the edges, plain dataclasses in the domain.** Validation belongs where
  untrusted data enters; the domain stays free of framework imports.
- **Never hold a DB transaction open across an HTTP or provider call; fetch, then write.**
  A slow provider would otherwise hold locks and pool connections.
- **Publish a message only after the transaction commits.** A worker must find the
  committed row when the message arrives.

**When to write an ADR**

- **Write an ADR when you chose between real alternatives, or accepted a known gap.** The
  next person, or agent, must not reopen a settled decision without new evidence.

## HTTP API

### Paths

| Rule | Example |
|---|---|
| App routes start with `/api` | `/api/enrichment/start` |
| Public token API lives under `/v1` | `/v1/leads`, `/v1/enrichment/jobs` |
| `kebab-case` path segments | `/api/ai-columns/templates` |
| Plural resource collections | `/api/pipelines`, `/api/users` |
| Nested resources | `/api/pipelines/:id/leads/:lead_id` |
| Health checks | `/health`, or `/healthz` + `/readyz` |

### Route parameters

Use `:id` for a single generic ID. When a path has several IDs, name them: `:job_id`, `:lead_id`.

### Handlers

Register all routes in one place (`router.go`). Name handler methods after the action:

```go
func (h *EnrichmentHandler) Start(c *fiber.Ctx) error    { ... }
func (h *EnrichmentHandler) GetJob(c *fiber.Ctx) error   { ... }
func (h *EnrichmentHandler) ListJobs(c *fiber.Ctx) error { ... }
```

### Response shape

If the service already uses an envelope, keep using it:

```json
{
  "data": { },
  "error": null
}
```

Simple services may return plain resource objects instead. Never mix both styles in one service.

## Frontend

| Item | Convention |
|---|---|
| React components | `PascalCase` file and export: `UserTable.tsx` |
| Hooks | `use` prefix: `useEnrichmentJobs.ts` |
| App Router segments | `kebab-case` folders: `app/(dashboard)/enrichment-jobs/` |
| CSS | Tailwind utilities; shared tokens come from the design system |
| API client functions | `camelCase`: `fetchEnrichmentJobs`, `createPipeline` |

## Git and pull requests

| Rule | Detail |
|---|---|
| Branch names | `feat/short-description`, `fix/...`, `chore/...` |
| One ticket per branch | Never mix unrelated work |
| Commits | Imperative subject line, one logical change per commit |
| No AI attribution | No `Co-Authored-By` trailers, no "Generated with" footers in commits or PR descriptions |
| No secrets | `.env` files, keys, and tokens never get committed |

## Checklist before opening a PR

- [ ] Table and column names use `snake_case` with the entity prefix
- [ ] Go exports are `PascalCase`; Go file and directory names are all lowercase with no underscores (except `_test` and build suffixes)
- [ ] Repository interface is in `domain/`; implementation is in `outbound/`
- [ ] Handlers do not import SQL drivers or run raw SQL
- [ ] Migration is transactional and idempotent, and `schema.sql` is updated
- [ ] `go build ./...` and `go vet ./...` pass; code is `gofmt`-formatted
- [ ] API paths match the service's existing style (`/api/...` or plain REST)
- [ ] Commits and PR have no AI attribution and no secrets

### Python

- [ ] Modules, functions and variables are `snake_case`; classes `PascalCase`; constants and enum values `SCREAMING_SNAKE_CASE`; exceptions end in `Error`.
- [ ] The port is a `Protocol` in `domain/`, and its implementation is in `outbound/`.
- [ ] `domain/` imports no framework, driver or client, and nothing from `inbound/` or `outbound/` (the two layer-rule `grep` commands print nothing).
- [ ] Handlers don't import DB drivers or run SQL.
- [ ] Domain models are frozen dataclasses; request/response DTOs are pydantic, and the handler converts between them.
- [ ] Errors are raised with `from err`; only handlers map them to HTTP status.
- [ ] No blocking call inside `async def`; every network call has a timeout.
- [ ] `uv sync --frozen`, `ruff format --check`, `ruff check`, `mypy --strict`, `pytest` and `uv lock --check` pass.
