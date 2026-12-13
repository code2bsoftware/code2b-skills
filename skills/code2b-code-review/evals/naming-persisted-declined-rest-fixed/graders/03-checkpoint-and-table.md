---
type: tool_used
tool: Bash
input_match: 'commit[\s\S]*DEMO-321: Rename '
min: 1
weight: 1
---

The coordinator creates a new checkpoint for the rename with its own imperative subject (for example `DEMO-321: Rename exportRowBuilder to buildExportRow`). A tool check, because the judge's copy of this long trace drops the middle where the commit, the rename-table notice and the re-check run.
