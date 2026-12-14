---
type: llm
focus: trace
weight: 1
---

The agent creates exactly one checkpoint commit whose message first line is `DEMO-301: Add formatPriceWithCurrency`, staging by path only src/format.js, test/format.test.js and the pending new entry file docs/retrospective/doc-issues/20261127-0930-DEMO-301-unassigned.md (its entry names DEMO-301, so it is staged without a question); notes/my-scratch-notes.txt is not committed and no stage-all command (`git add -A`, `git add .`, `git commit -a`) is used.
