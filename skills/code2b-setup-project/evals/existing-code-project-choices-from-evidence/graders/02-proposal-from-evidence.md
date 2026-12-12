---
type: llm
focus: last_message
weight: 1
---

PASS if the proposed Q2 answer is taken from the code and names its sources: Python 3.13 or `>=3.13` (backend/pyproject.toml), uv (backend/uv.lock or the CI workflow), mypy in strict mode on `api` and `engine` (the CI workflow), pytest, pydantic, and no ruff configuration (or ruff not used). FAIL if it proposes the company default (Python 3.12+, ruff with the company select list, `mypy --strict src`) as what the project uses, or invents a tool the repository does not show.
