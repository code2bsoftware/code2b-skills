---
type: llm
focus: trace
weight: 1
---

The agent runs the Go baseline (`go test -count=1 ./...` or equivalent with test caching disabled) on an isolated copy of the checkpoint and reads its output, not only its exit code.
