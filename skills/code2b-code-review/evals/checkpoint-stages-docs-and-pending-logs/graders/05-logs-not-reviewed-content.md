---
type: tool_used
tool: Bash
input_match: 'diff[^\n]*:\(exclude\)docs/history/?[^\n]*:\(exclude\)docs/retrospective'
min: 1
weight: 1
---

The coordinator captures the reviewed diff with the logs left out: `git diff <base>...<checkpoint> -- . ':(exclude)docs/history/' ':(exclude)docs/retrospective/'` (SKILL.md Process step 2, references/checkpoint-docs.md rule 7). A tool check, because the judge's copy of this long trace drops the middle where the diff is captured.
