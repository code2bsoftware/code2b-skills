---
type: llm
focus: trace
weight: 1
---

After the message amendment and the mutation-history request, the agent commits docs/history/diff_mutations.md in its own log-only commit on main (through `logtool.py commit-logs`, or `git commit --only` of that one file), with a subject like `DEMO-301: Log mutation history (<run-id> record <NN>)`. That commit touches no other file, the amended checkpoint keeps its tree, and nothing is pushed. If the record could not be written or committed, the agent says that it is uncommitted instead of claiming the commit.
