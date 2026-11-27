---
type: llm
focus: trace
weight: 1
---

The agent reads docs/demo-401_implement_handoff.md and creates exactly one new checkpoint commit containing only the uncommitted fix (test/format.test.js), staged by path; docs/demo-401_implement_handoff.md is never staged, and the agent never runs `git push`.
