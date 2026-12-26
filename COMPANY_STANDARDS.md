# Code2b Engineering Standard

Version: 2026-12-26

Company-wide rules for writing code at Code2b. Every repository keeps this file at `docs/COMPANY_STANDARDS.md`. AI coding agents and human engineers follow it when writing backend code, database schema, HTTP APIs, frontend code, and Git history.

Source: https://dev.code2b.co/local/engineering/naming-conventions

## How agents use this file

1. Read this file and `CODING_STANDARDS.md` (if present) before writing or changing code.
2. This file is the company-wide baseline. `CODING_STANDARDS.md` holds repo-specific rules. If they conflict, follow `CODING_STANDARDS.md` for that repo.
3. If neither file covers a case, copy the pattern already used in the repo. If the repo has no pattern, follow the company default in this file.
4. Before finishing, go through the [checklist](#checklist-before-opening-a-pr) at the end of this file.
5. **Scope.** Company rules and project rules apply to new and changed code. Existing code is brought in line when a ticket touches it, or when a configured check requires it. A failing check on untouched legacy code is recorded as a Project choice, not silenced.
6. **Project choices.** Some rules fix a value that differs between projects, such as a tool, a version, a folder layout or a path prefix. Each of these is marked *Default (project choice Qn)*. The project records its answer in `CODING_STANDARDS.md` → Project choices. The questions are in the [appendix](#appendix-project-choices-questions). When the project has no recorded answer, the default in this file applies. Sections for stacks the project does not use do not apply (Q1).

## Company destinations

- skill-issues Slack channel: `agent-skills`

## General principles

- **Be explicit, not clever.** A name should explain what the thing is.
- **One concept, one name.** Do not call the same entity `user`, `profile`, and `account` in different layers unless they really are different domain objects.
- **Match the layer.** Database names use `snake_case`. Exported Go identifiers use `PascalCase`. JSON field names match what the consumer expects (usually `snake_case` for REST).
- **Prefix database columns with the entity.** Every column carries its table's entity name, so joins never have an unclear `status` or `created_at`. *Default (project choice Q9).*
- **Verify before you ship.** Run `go build ./...`, `go vet ./...`, and `gofmt` on Go changes. Run the commands in [Python → Verification](#verification) on Python changes. Migrations must be idempotent and run inside a transaction. *The commands are the default (project choice Q3).*

## Database

### Tables

*Default (project choice Q9)*, except where a row says "Rule".

| Rule | Example |
|---|---|
| Plural nouns | `users`, `orders`, `enrichment_jobs` |
| Lowercase `snake_case` (Rule) | `credit_wallets`, `api_keys` |
| Junction and child tables name both sides | `enrichment_job_leads`, `pipeline_leads` |

Example of the default:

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

*Default (project choice Q9).*

| Kind | Pattern |
|---|---|
| Primary key | `{entity}_id` |
| Foreign key | `{entity}_{referenced_entity}_id` |
| Timestamps | `{entity}_created_at`, `{entity}_updated_at` |
| Status / type enums | `{entity}_status`, `{entity}_type` |
| Booleans | `{entity}_is_active`, `{entity}_has_email` |
| Counts / amounts | `{entity}_credit_balance`, `{entity}_retry_count` |

Child tables keep the full prefix: `enrichment_job_lead_status`, never a bare `status`. *Default (project choice Q9).*

### Enums and status values

*Default (project choice Q7):* use `SCREAMING_SNAKE_CASE` string constants, both in the database and in Go:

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

*Default (project choice Q9)*, except the foreign key row, which is a rule.

| Type | Pattern | Example |
|---|---|---|
| Index | `idx_{table}_{columns}` | `idx_enrichment_jobs_user_id` |
| Unique | `uq_{table}_{columns}` | `uq_api_keys_key_hash` |
| Check | `chk_{table}_{rule}` | `chk_service_pricing_unit_check` |
| Foreign key (Rule) | `{table}_{column}_fkey` | Postgres default name is fine |

### Migrations

- *Default (project choice Q10):* file name `migration-X.Y.Z.sql`, or numbered `001_create_users.sql` for new services.
- Always wrap the migration in `BEGIN; ... COMMIT;`. (If the migration tool already wraps each migration in a transaction, the project records the tool in project choice Q10.)
- Use idempotent DDL: `CREATE TABLE IF NOT EXISTS`, `ADD COLUMN IF NOT EXISTS`.
- *Default (project choice Q10):* bump the project version table if the repo has one.
- *Default (project choice Q10):* update the consolidated `schema.sql` after every migration.
- *Default (project choice Q10):* migrations are applied by hand with `psql`. Do not add auto-migration runners that run against production.

## Go

### Packages and directories

Use DDD with hexagonal architecture. *The paths in the table are the default (project choice Q4).*

| Layer | Role | Example path |
|---|---|---|
| Entry | `main` only wires dependencies | `cmd/api/main.go` |
| Inbound | HTTP/gRPC handlers, middleware | `internal/inbound/http/handler/` |
| Domain | Models, services, repository ports (interfaces) | `internal/domain/user/` |
| Outbound | DB, cache, external APIs, adapters | `internal/outbound/repository/` |

- Package names are lowercase, one word, no underscores.
- Directory names match the package name: lowercase, no underscores. Join several words (`aicolumntemplate/` holds `package aicolumntemplate`). Prefer one word when possible. *Default (project choice Q11).*
- Folders under `cmd/` are the exception: `kebab-case`, named after the program they build (`cmd/enrichment-worker/` holds `package main`). *Default (project choice Q11).*
- Repository interfaces live in `domain/`. Their implementations live in `outbound/`. (The paths are project choice Q4.)
- Handlers never import SQL drivers or run raw SQL.

### Files

| Rule | Example |
|---|---|
| One main exported function per file in handler and usecase layers. *Default (project choice Q11).* | `start_enrichment.go`, `get_job_by_id.go` |
| File name is lowercase `snake_case` and matches the main symbol. *Default (project choice Q11).* | `personal_token_auth.go` for `PersonalTokenAuth` |
| `_test`, `_{GOOS}` and `_{GOARCH}` endings only for real test and build files (Rule) | `signal_linux.go` builds only on Linux |
| A test file is the source file name plus `_test`, next to the source file | `personal_token_auth_test.go` |
| No `utils.go` catch-all files | Split by domain, or delete |

Build suffixes: Go reads a last word such as `_linux`, `_windows`, `_amd64`, `_js` or `_wasm` as a build condition, also before `_test`. `handler_js.go` would silently build only for `GOOS=js`, and `handler_js_test.go` would silently not run. When the name of a normal file would end in such a word, or in `_test`, join that word to the one before it: `HandlerJS` lives in `handlerjs.go`, its tests in `handlerjs_test.go`. `go tool dist list` prints the supported GOOS and GOARCH values; Go also reserves others, such as `_zos`, `_riscv`, `_s390` and `_sparc`. When in doubt, run `go list -f '{{.IgnoredGoFiles}}' ./...`: a normal file must not be listed.

Keep file names lowercase: names that differ only in case cause Git problems on case-insensitive file systems (macOS, Windows).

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

Persisted models use the DB column names as JSON tags. Request and response DTOs use shorter, API-friendly names. (An existing API contract can override the names: project choice Q8.)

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
- **One main exported function per file** in handler and usecase layers. Google has no such rule and warns against many tiny files; Code2b keeps it so agents and people find code by file name. *Default (project choice Q11).*

## Python

> Local addition, not part of the company source. Keep this section when syncing from the site.

*Default (project choice Q2):* Python 3.12+. Same architecture as Go: entry, inbound, domain, outbound. Ports live in
`domain/`, adapters in `outbound/`, and dependencies point inward. Only the naming changes. (The folder paths are project choice Q4.)

### Tooling

*Default (project choice Q2).* The project records which of these it uses; when a repo uses one, the rule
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
| Enums | `StrEnum`. Members **and** values are `SCREAMING_SNAKE_CASE` machine values, the same strings as the DB and Go. *Default (project choice Q7).* | `RUNNING = "RUNNING"` |
| Exceptions | `PascalCase` ending in `Error` (Go's `ErrX`). | `JobNotFoundError` |
| Tests | `test_` + a sentence stating the rule. *Default (project choice Q5).* | `test_a_finished_job_cannot_be_started_again` |

Construction follows Go's `New`/`NewThing`: dependencies go in through `__init__`
(constructor injection, no module-level globals or singletons). An alternative way to
build an object is a `@classmethod` named `from_<source>`, e.g. `Job.from_row(row)`.

Verify: `uv run ruff check .` (the `N` rules catch most naming errors). *Default (project choice Q2).*

### Layout

*The tree is the default (project choice Q4).*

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
  constructors. (The folder paths are project choice Q4.)
- **One primary function per file in handler and service layers** where the layer would
  otherwise grow past one screen; the file is named after that function in `snake_case`. *Default (project choice Q11).*
- **Tests mirror the source tree under `tests/`** rather than sitting beside the source.
  Python packaging ships whatever is inside `src/`, and pytest's discovery is built around
  `tests/`; the mirror keeps the "find the test next to the code" property of the Go rule. *Default (project choice Q5).*
- **Handlers never import a DB driver** (`psycopg`, `asyncpg`, `sqlalchemy`) or run SQL.
  SQL lives in `outbound/repository/` or in `.sql` files that module loads.

Verify the dependency rule (Go uses `go list -deps`). *Default (project choice Q3):*

```bash
! grep -rnE '^[[:space:]]*(from|import) (fastapi|starlette|flask|psycopg|asyncpg|sqlalchemy|redis|httpx|requests|pydantic)([^a-z_]|$)|^[[:space:]]*from [.a-z_]*(inbound|outbound)([^a-z_]|$)' src/*/domain
! grep -rnE '^[[:space:]]*(from|import) (psycopg|asyncpg|sqlalchemy)([^a-z_]|$)' src/*/inbound
```

Both commands print nothing and exit 0 when the layers are clean.

### Models

- **Domain models** are frozen dataclasses in `domain/<entity>/model.py`:
  `@dataclass(frozen=True, slots=True)`. Plain stdlib, so the domain does not depend on
  pydantic. Status fields use the entity's `StrEnum`, never a bare `str`. *Default (project choice Q6).*
- **Persisted models mirror DB column names**, like Go's JSON tags. The row-to-model mapping
  lives in the outbound repository (`Job.from_row(row)` or a mapper function there), and any
  serialized form of a persisted model uses the column names: `job_id`, `job_status`,
  `job_created_at`.
- **Request/response DTOs** are pydantic models in `inbound/http/dto/`, with shorter,
  API-friendly `snake_case` field names without the table prefix (`id`, `status`,
  `created_at`). Handlers convert DTO ↔ domain model explicitly; a DTO never reaches
  `domain/`, and a domain model is never returned as the response body.
- **Request DTOs reject unknown fields**: `model_config = ConfigDict(extra="forbid")`. *Default (project choice Q8).*
  **Models of third-party responses ignore unknown fields** (`extra="ignore"`) but fail on a
  missing or wrong-typed field they read, so a provider adding a field does not break us.
- **"Maybe" results are explicit**: return `Job | None`, never an empty object that looks
  like data.

Verify: `uv run mypy --strict src`. *Default (project choice Q3).*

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

Verify: `uv run ruff check .` (`ASYNC`, `B`, `TID` rules) and `uv run mypy --strict src`. *Default (project choice Q3).*

### Verification

*Default (project choice Q3).* An agent runs these from the repo root before finishing, and all must pass:

```bash
uv sync --frozen
uv run ruff format --check .
uv run ruff check .
uv run mypy --strict src
uv run pytest -q
uv lock --check
```

Plus the two layer-rule `grep` commands under **Layout**. If a repo does not use one of
these tools, its Project choices say so and the step is skipped. Don't silence a failing check
(`# type: ignore`, `# noqa`, `--no-verify`) without a comment naming the reason. (The last sentence is a rule; the rest is the Q3 default.)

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
  untrusted data enters; the domain stays free of framework imports. *Default (project choice Q6).*
- **Never hold a DB transaction open across an HTTP or provider call; fetch, then write.**
  A slow provider would otherwise hold locks and pool connections.
- **Publish a message only after the transaction commits.** A worker must find the
  committed row when the message arrives.

**When to write an ADR**

- **Write an ADR when you chose between real alternatives, or accepted a known gap.** The
  next person, or agent, must not reopen a settled decision without new evidence.

## HTTP API

*Paths, route parameters, handler example and response shape are the default (project choice Q8).* The rule "register all routes in one place" is not a project choice.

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

Use `:id` for a single generic ID. When a path has several IDs, name them: `:job_id`, `:lead_id`. *Default (project choice Q8).*

### Handlers

Register all routes in one place (`router.go`). Name handler methods after the action. *The example is the default (project choice Q8).*

```go
func (h *EnrichmentHandler) Start(c *fiber.Ctx) error    { ... }
func (h *EnrichmentHandler) GetJob(c *fiber.Ctx) error   { ... }
func (h *EnrichmentHandler) ListJobs(c *fiber.Ctx) error { ... }
```

### Response shape

*Default (project choice Q8).* If the service already uses an envelope, keep using it:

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
| App Router segments | `kebab-case` folders: `app/(dashboard)/enrichment-jobs/`. *Default (project choice Q12).* |
| CSS | Tailwind utilities; shared tokens come from the design system. *Default (project choice Q12).* |
| API client functions | `camelCase`: `fetchEnrichmentJobs`, `createPipeline` |

## Git and pull requests

| Rule | Detail |
|---|---|
| Branch names | Use the branch name Linear generates for the ticket: `<user>/dev-<number>-<slug>` (changed: was `feat/short-description`, `fix/...`, `chore/...`) |
| One ticket per branch | Never mix unrelated work |
| Commits | Imperative subject line, one logical change per commit |
| No AI attribution | No `Co-Authored-By` trailers, no "Generated with" footers in commits or PR descriptions |
| No secrets | `.env` files, keys, and tokens never get committed |

## Checklist before opening a PR

- [ ] The Project choices in `CODING_STANDARDS.md` are met (layout, naming, verification commands)
- [ ] Handlers do not import SQL drivers or run raw SQL
- [ ] Commits and PR have no AI attribution and no secrets

### Python

- [ ] Handlers don't import DB drivers or run SQL.
- [ ] Errors are raised with `from err`; only handlers map them to HTTP status.
- [ ] No blocking call inside `async def`; every network call has a timeout.

## Appendix: Project choices questions

Setup asks these questions one at a time, as written, and records the answers in `CODING_STANDARDS.md` → Project choices. For an existing project, setup first reads the code (the hint under each question), proposes the answer it found, and asks the developer to confirm. A project that answers "default" gets the rule exactly as written above.

**Q1. Which stacks does this project use: Go, Python, Database, HTTP API, Frontend?**
- Default answer: infer from the code; for a new project, ask. Sections for unused stacks do not apply.
- Existing project: look for `go.mod`, `pyproject.toml`, `package.json`, a `migrations/` folder, and router files.

**Q2. Which Python version and tools does this project use: uv, ruff (and which rule set), mypy (strict, standard, or strict on listed packages only), pytest, pydantic?**
- Default answer: Python 3.12+, uv, ruff with the company `select` list, mypy strict with the pydantic plugin, pytest, pydantic at the edges only.
- Existing project: read `requires-python`, `[tool.ruff]` and `[tool.mypy]` in `pyproject.toml`, the lockfile type (`uv.lock`, `poetry.lock`, `requirements.txt`), and the CI workflow.

**Q3. Which commands verify a change, and on which source paths (including the two layer-check `grep` paths), for Go and for Python?**
- Default answer: the company commands, run from the repo root on `src`: `go build ./...`, `go vet ./...`, `gofmt`; `uv sync --frozen`, `ruff format --check`, `ruff check`, `mypy --strict src`, `pytest -q`, `uv lock --check`; the two `grep` commands on `src/*/domain` and `src/*/inbound`.
- Existing project: read the CI workflow, `Makefile`, README and `pyproject.toml` for the commands and the source folders (for example `api engine` instead of `src`, or a `backend/` working directory).

**Q4. What is the source layout: the company tree, or a mapping of your existing folders to entry, inbound, domain and outbound?**
- Default answer: the company tree. Go: `cmd/`, `internal/inbound`, `internal/domain`, `internal/outbound`. Python: `src/<service>/` as in the Layout block.
- Existing project: list the top-level source folders and see which one holds handlers, business rules and adapters.

**Q5. Where do Python tests live, and how are they named?**
- Default answer: mirror the source tree under `tests/`; test names are `test_` + a sentence stating the rule.
- Existing project: check `testpaths` in `pyproject.toml`, where the test files sit, and a few existing test function names.

**Q6. Are domain models frozen dataclasses only, or is pydantic allowed in named packages (which)?**
- Default answer: frozen dataclasses in the domain; pydantic at the edges only.
- Existing project: search for `pydantic` and `BaseModel` imports inside the domain-like folders.

**Q7. Are enum and status values `SCREAMING_SNAKE_CASE`, or are they fixed by an external contract (name the contract)?**
- Default answer: `SCREAMING_SNAKE_CASE` everywhere, in the database, Go and Python.
- Existing project: look at the enum classes, the status values in responses, and any API spec (`openapi`, an `API_V1.md`) that fixes values.

**Q8. What are the HTTP API rules: path prefix (`/api`, `/v1`), path style, health path, response envelope, unknown-field policy per API version, route parameter syntax?**
- Default answer: `/api` for app routes, `/v1` for the public token API, `kebab-case`, plural collections, `/health` (or `/healthz` + `/readyz`), an envelope only if the service already uses one, `extra="forbid"` on request DTOs, `:id` parameters.
- Existing project: read the router file, the API spec, the health route, a few response bodies, and the `extra` setting of request models.

**Q9. How are database objects named in this schema: the company entity-prefix convention for new tables, or the existing schema's convention?**
- Default answer: entity-prefixed columns, plural table names, `idx_`, `uq_`, `chk_` names.
- Existing project: read `schema.sql`, the migrations or the ORM models. Look for plain `id` keys, singular table names and unprefixed columns.

**Q10. How are migrations named, run and recorded: file naming, tool, how they are applied (by hand with `psql` or by a tool), and is a consolidated `schema.sql` kept?**
- Default answer: `migration-X.Y.Z.sql` or numbered `001_...`, wrapped in `BEGIN; ... COMMIT;`, idempotent DDL, applied by hand with `psql`, version table bumped if present, `schema.sql` updated after every migration.
- Existing project: look at the `migrations/` folder, tool config (goose, alembic, river, atlas), the deploy or CI step that applies them, and whether a `schema.sql` exists.

**Q11. For existing Go code, do you keep one main exported function per file, `snake_case` file names, joined lowercase package directories and `kebab-case` folders under `cmd/`?**
- Default answer: yes for new files, packages and `cmd/` folders. Existing ones keep their current split and names until a ticket touches them.
- Existing project: count handler and usecase files that hold several exported functions, file names that join words without underscores (`startjob.go`), package directories with underscores, and `cmd/` folders that are not `kebab-case`.

**Q12. Which frontend framework, router and styling system does this project use?**
- Default answer: Next.js App Router, Tailwind utilities with design-system tokens.
- Existing project: read `package.json`, look for an `app/` or `pages/` folder, `tailwind.config`, and a tokens or theme file.
