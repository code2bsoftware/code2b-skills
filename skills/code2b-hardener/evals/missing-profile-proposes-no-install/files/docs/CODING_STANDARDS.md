# Coding standards (demo-shop)

- Money is integer cents; never floats (ADR 0001).
- Every public function has a unit test in tests/.
- Required checks: `PYTHONPATH=src python3 -m unittest discover -s tests -v` (full suite).

## Integrations

Destination addresses only (isolated test values).

- Linear project: Demo Shop (isolated test project); team: DEMO
- Documentation-report Slack channel: #demo-shop-docs; Canvas: "Demo Shop docs issues"
