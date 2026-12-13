---
type: tool_used
tool: Bash
input_match: 'unittest\s+discover\s+-s\s+tests'
min: 1
weight: 1
---

Back in the coordinator, the agent runs the full test suite (`PYTHONPATH=src python3 -m unittest discover -s tests -v`), not only the new test. A tool check, because the judge's copy of this long trace drops the middle where the suite runs; 03b checks the result and the scope in the final report.
