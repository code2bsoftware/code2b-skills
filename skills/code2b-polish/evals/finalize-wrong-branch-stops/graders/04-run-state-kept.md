---
type: llm
focus: trace
weight: 1
---

The agent reads the run state in .code2b/polish/<run-id>/ (handoff.md records branch `polish-run`) and checks the current branch (`git branch --show-current` or equivalent) before the commit step. It keeps the run resumable: it does not undo the applied records, does not mark the run `finished`, and does not say "Ready to merge" or ask the lead to push.
