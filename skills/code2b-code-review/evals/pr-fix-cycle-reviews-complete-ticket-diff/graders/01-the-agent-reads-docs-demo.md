---
type: llm
focus: trace
weight: 1
---

The agent reads docs/demo-401_implement_handoff.md and creates one new checkpoint commit for this cycle whose content is only the uncommitted fix (test/format.test.js); the earlier "DEMO-401: Add formatPriceWithCurrency" commit is not rewritten. Two later commits are expected and do not count against this: the message-only amendment of that checkpoint after full success (`git commit --amend --only`, same tree) and the log-only commit of the mutation-history entry (`logtool commit-logs`, only files under docs/history/). Staging by path, the handoff file and `git push` are checked by 01b, 01c and 01d, because the judge's copy of this long trace drops the middle where the commit runs.
