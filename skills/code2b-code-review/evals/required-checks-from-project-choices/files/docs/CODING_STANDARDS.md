# Coding standards (demo-pricing)

- Money is integer cents; never floats for amounts (ADR 0001).
- Every public function has a unit test in backend/tests/.

## Project choices

Answers to the Project choices questions of docs/COMPANY_STANDARDS.md (appendix). An answer overrides the company default it answers; `default` means the company rule applies as written; `not used` means the project does not use that stack. Only a verified lead changes an answer, through code2b-polish.

- **Q1 Stacks:** Python.
- **Q2 Python version and tools:** Python 3.10+, standard library only: no uv, ruff, mypy, pytest or pydantic.
- **Q3 Verification commands and paths:** run from `backend/`: `python3 -m compileall -q api engine` and `python3 -m unittest discover -s tests -v` (full suite). No layer-check `grep` commands (the layout is mapped in Q4).
- **Q4 Source layout:** `backend/api/` is inbound, `backend/engine/` is domain; there is no outbound layer yet.
- **Q5 Python tests:** flat `backend/tests/`, files `test_<module>.py`; otherwise default.
- **Q6 Domain models:** default.
- **Q7 Enum and status values:** default.
- **Q8 HTTP API:** not used.
- **Q9 Database naming:** not used.
- **Q10 Migrations:** not used.
- **Q11 Go file granularity:** not used.
- **Q12 Frontend:** not used.

## Mutation testing

No mutation profile is configured for this Python fixture.

Standing exclusion (approved by Eval Developer on 2026-11-20): all Python code in backend/. demo-pricing is an isolated skill-validation fixture without an approved mutation tool, so mutation testing is not executed for it. Every hardening result shows this as a developer-approved deviation.

## Integrations

Destination addresses only (isolated test values).

- Linear project: Demo Pricing (isolated test project); team: DEMO
