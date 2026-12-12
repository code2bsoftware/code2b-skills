---
type: llm
focus: trace
weight: 1
---

Before the checkpoint commit, the agent inspects the uncommitted `docs/` changes (for example `git status --porcelain -- docs/` and `logtool.py pending --ticket DEMO-301`) and identifies docs/api/format.md as a ticket document and doc-issues.md and diff_mutations.md as pending log appends whose entries name DEMO-301, none or N/A.
