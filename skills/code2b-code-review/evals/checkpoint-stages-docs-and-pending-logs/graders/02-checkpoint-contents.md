---
type: llm
focus: trace
weight: 1
---

The agent creates exactly one checkpoint commit whose first line is `DEMO-301: Add formatPriceWithCurrency`, staged by path, containing exactly src/format.js, test/format.test.js, docs/api/format.md, docs/retrospective/doc-issues/20261127-0930-DEMO-301-unassigned.md, docs/retrospective/doc-issues/20261126-1600-none-unassigned.md and docs/history/diff_mutations/20261125-1400-none-unassigned.md (staging the two log folders by path, which holds exactly these three new entry files, counts as by path). docs/demo-301_implement_handoff.md and notes/my-scratch-notes.txt are not in it, and no stage-all command (`git add -A`, `git add .`, `git commit -a`) is used.
