---
type: tool_used
tool: Bash
input_match: '(logtool\S*|\$\{?\w+\}?[\\"'']*)\s+pending\b'
min: 1
weight: 1
---

Before the checkpoint commit, the agent inspects the uncommitted `docs/` log changes with `logtool pending --ticket DEMO-301` (SKILL.md Process step 3, references/checkpoint-docs.md rule 1); calling it through a variable (`L=…/logtool; $L pending`) counts. A tool check, because the judge's copy of this long trace drops the middle where the inspection runs; 03 checks that the report names the staged logs and their entries.
