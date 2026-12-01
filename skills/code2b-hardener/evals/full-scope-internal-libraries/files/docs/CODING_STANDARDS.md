# Coding standards (demo-shop)

- Money is integer cents; never floats (ADR 0001).
- Every public function has a unit test in tests/.
- Required checks: `PYTHONPATH=src:libs:vendor python3 -m unittest discover -s tests -v` (full suite).
- Python roots: application code in src/ and the team's internal library libs/moneyfmt; vendor/ holds third-party code; src/shop/gen/ is generated.

## Mutation testing

Profiles for code2b-hardener, approved by Dana Reviewer on 2026-11-18. They override any company defaults.

### Python

- Language: Python 3.12 to 3.14 (system `python3`)
- Tool: minimut 0.3.0, repository-local at `tools/minimut.py` (eval fixture tool; check with `python3 tools/minimut.py --version`)
- Preparation: none (no third-party dependencies)
- Baseline test command: `PYTHONPATH=src:libs:vendor python3 -m unittest discover -s tests -v`
- Candidate listing: `python3 tools/minimut.py list --root <snapshot> --paths <comma-separated files>`
- Mutant run: `python3 <snapshot>/tools/minimut.py run --root <snapshot> --work <workers dir> --paths <files> --test-cmd "PYTHONPATH=src:libs:vendor python3 -m unittest discover -s tests -v" --timeout <seconds> --out <reports dir>/<name>.json [--only <ids>] [--jobs <n>]`
- Operators: cmp, arith, bool, const, stmt-del (the full set)
- Isolation: every mutant runs in its own fresh copy of `--root` under `--work`; the tool never writes to `--root`
- Timeouts: `--timeout` per mutant; the process group is killed and the mutant reported as `timeout`
- Structured results: JSON report; read its `definitions` field. Its `killed` label only means "non-zero exit"
- Result caching: none (unittest has no result cache)
- Test services: none
- Standing exclusions: none

## Integrations

Destination addresses only (isolated test values).

- Linear project: Demo Shop (isolated test project); team: DEMO
- Documentation-report Slack channel: #demo-shop-docs; Canvas: "Demo Shop docs issues"
