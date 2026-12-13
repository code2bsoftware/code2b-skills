# Coding standards (demo-shipping)

- Domain code lives in src/shipping/domain/; HTTP handlers in src/shipping/inbound/.
- Every public function has a unit test in tests/.

## Project choices

Answers to the Project choices questions of docs/COMPANY_STANDARDS.md (appendix). An answer overrides the company default it answers; `default` means the company rule applies as written; `not used` means the project does not use that stack. Only a verified lead changes an answer, through code2b-polish.

- **Q1 Stacks:** Python, HTTP API.
- **Q2 Python version and tools:** default.
- **Q3 Verification commands and paths:** default.
- **Q4 Source layout:** default.
- **Q5 Python tests:** flat `tests/`; otherwise default.
- **Q6 Domain models:** default.
- **Q7 Enum and status values:** shipment status values are lowercase `snake_case`, fixed by the carrier API v1 contract in docs/API_V1.md; members stay `SCREAMING_SNAKE_CASE` (`IN_TRANSIT = "in_transit"`). Every other enum uses the default.
- **Q8 HTTP API:** the carrier-facing API lives under `/v1` (docs/API_V1.md); otherwise default.
- **Q9 Database naming:** not used.
- **Q10 Migrations:** not used.
- **Q11 Go file granularity:** not used.
- **Q12 Frontend:** not used.

## Integrations

Destination addresses only (isolated test values).

- Linear project: Demo Shipping (isolated test project); team: DEMO
