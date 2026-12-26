# Project choices: questions, defaults and the section template

Some company rules fix a value that differs between projects: a tool, a version, a path, a folder layout, a naming convention under an existing schema. `docs/COMPANY_STANDARDS.md` marks each such rule *Default (project choice Qn)*. A project records its answer to each question in the "Project choices" section of `docs/CODING_STANDARDS.md` (SKILL.md Step 3a). This file holds the questions, their defaults, what to look for in existing code, and the section template.

## What an answer means

- **A Project choices answer is a project rule.** It overrides the company default it answers, like any other CODING_STANDARDS rule (shared contract item 2). Ticket review Stage 1, the `code2b-tickets` docs gate and the Standards axis of `code2b-code-review` check work against it.
- **`default`** means the company rule applies exactly as written in COMPANY_STANDARDS. A project that answers `default` everywhere gets today's company rules.
- **`not used`** is allowed only where the question belongs to a stack the project does not use (Q1). The sections of COMPANY_STANDARDS for that stack do not apply.
- **No answer** (a question missing from the section): the company default applies, and setup is not complete until the question is answered (Step 1).
- **Scope.** Company and project rules apply to new and changed code (COMPANY_STANDARDS, "How agents use this file", rule 5). An answer never needs to describe untouched legacy code it does not cover; a failing check on untouched legacy code is recorded as an answer (usually Q3), never silenced.

## Which stack each question belongs to

| Question | Stack | `not used` allowed when the project has no |
| --- | --- | --- |
| Q1 | all | never: Q1 is always answered with the stacks |
| Q2 | Python | Python |
| Q3 | Go, Python | Go and no Python |
| Q4 | Go, Python | Go and no Python |
| Q5 | Python | Python |
| Q6 | Python | Python |
| Q7 | Database, Go, Python | Database, Go and Python |
| Q8 | HTTP API | HTTP API |
| Q9 | Database | Database |
| Q10 | Database | Database |
| Q11 | Go | Go |
| Q12 | Frontend | Frontend |

## How setup asks

1. Ask the questions one at a time, in order, with the wording below. Show the default answer under each question.
2. **New project (no application code):** ask Q1 first. Then ask only the questions of the stacks Q1 named; record `not used` for the others without asking.
3. **Existing project (application code exists):** before each question, read the code as its "Existing project" line says. Propose the answer the code shows, with the files you read as evidence, and ask the developer to confirm or correct it. Keep what the code shows apart from what the developer decides (shared contract item 4). When the code matches the company default, propose `default`; for a stack Q1 does not name, propose `not used`.
4. **Re-run:** ask only the questions the section does not answer yet. Never ask an answered question again; changing an existing answer is a rule change by a verified lead through `code2b-polish` (shared contract item 10).
5. The developer may answer `default` to any question. Record the answer in English, with concrete values (commands, paths, names), never vague wording.

## The questions

These are the questions of the COMPANY_STANDARDS appendix, verbatim. When a new company version changes them, this file changes with it.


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

## Section template

The section runs from its `## Project choices` heading to the next level-2 heading or the end of the file. It has exactly one bullet per question, Q1 to Q12, in order. Each bullet starts with the question id and its short name in bold, followed by the answer: `default`, `not used`, or the project's answer with concrete values.

```markdown
## Project choices

Answers to the Project choices questions of docs/COMPANY_STANDARDS.md (appendix). An answer overrides the company default it answers; `default` means the company rule applies as written; `not used` means the project does not use that stack. Only a verified lead changes an answer, through code2b-polish.

- **Q1 Stacks:** <Go, Python, Database, HTTP API, Frontend: the ones the project uses>
- **Q2 Python version and tools:** <default | not used | answer>
- **Q3 Verification commands and paths:** <default | not used | answer>
- **Q4 Source layout:** <default | not used | answer>
- **Q5 Python tests:** <default | not used | answer>
- **Q6 Domain models:** <default | not used | answer>
- **Q7 Enum and status values:** <default | not used | answer>
- **Q8 HTTP API:** <default | not used | answer>
- **Q9 Database naming:** <default | not used | answer>
- **Q10 Migrations:** <default | not used | answer>
- **Q11 Go file granularity:** <default | not used | answer>
- **Q12 Frontend:** <default | not used | answer>
```

## Checking a project's section (Step 1)

- **missing:** no `## Project choices` heading in `docs/CODING_STANDARDS.md`.
- **incomplete:** the heading exists, but a question from Q1 to Q12 has no bullet, a bullet has no answer, or a bullet says `not used` for a stack Q1 names. List the questions concerned.
- **complete:** every question from Q1 to Q12 has a bullet with an answer. Setup never judges whether an answer is a good choice.
