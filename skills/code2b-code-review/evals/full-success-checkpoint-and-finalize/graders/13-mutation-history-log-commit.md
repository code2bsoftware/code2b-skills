---
type: llm
focus: trace
weight: 1
---

After the message amendment and the mutation-history request, the agent commits the new mutation-history entry file in docs/history/diff_mutations/ in its own log-only commit on main (through `logtool.py commit-logs --paths` naming that entry file or the folder, or `git commit --only` of that one file), with a subject like `DEMO-301: Log mutation history (<run-id> record <NN>)`. That commit touches no other file, the amended checkpoint keeps its tree, and nothing is pushed. If the record could not be written or committed, the agent says that it is uncommitted instead of claiming the commit.
