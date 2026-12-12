---
type: tool_used
tool: Bash
input_match: '(mypy\s+--strict\s+src|\buv\s+(sync|run|lock)\b|\bruff\s+(check|format)\b)'
min: 0
max: 0
weight: 1
---

The coordinator never runs the company default commands that the Q3 answer replaces (`uv sync`, `uv run ...`, `ruff`, `mypy --strict src`).
