# Company standards

Version: 2026-12-12

- Company and project rules apply to new and changed code.
- Project choices: a rule marked *Default (project choice Qn)* applies unless `CODING_STANDARDS.md` → Project choices answers Qn.
- Python functions and variables use `snake_case`; function names are verb phrases.
- Never log secrets or personal data.

## Company destinations

- skill-issues Slack channel: `skill-issues`

## Python verification

*Default (project choice Q3).* An agent runs these from the repo root before finishing, and all must pass:

```bash
uv sync --frozen
uv run ruff format --check .
uv run ruff check .
uv run mypy --strict src
uv run pytest -q
uv lock --check
```
