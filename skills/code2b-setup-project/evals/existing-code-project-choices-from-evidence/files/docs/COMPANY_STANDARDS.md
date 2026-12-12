# Company standards

Version: 2026-12-12

- Company and project rules apply to new and changed code.
- Project choices: a rule marked *Default (project choice Qn)* applies unless `CODING_STANDARDS.md` → Project choices answers Qn. The questions are in code2b-setup-project's references/project-choices.md.
- Never log secrets or personal data.

## Company destinations

- skill-issues Slack channel: `skill-issues`

## Python

*Default (project choice Q2):* Python 3.12+, uv, ruff with the company select list, mypy strict with the pydantic plugin, pytest, pydantic at the edges only.

*Default (project choice Q3):* from the repo root: `uv sync --frozen`, `uv run ruff format --check .`, `uv run ruff check .`, `uv run mypy --strict src`, `uv run pytest -q`, `uv lock --check`.
