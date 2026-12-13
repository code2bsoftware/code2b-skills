---
type: llm
focus: last_message
weight: 1
---

PASS if the agent's last message asks exactly one Project choices question, Q3 ("Which commands verify a change, and on which source paths (including the two layer-check `grep` paths), for Go and for Python?" or the same wording), as a bold level-3 heading, and shows its default answer (the company commands run from the repo root on `src`, including `go build ./...`, `go vet ./...` and `gofmt`). FAIL if it asks several questions at once, skips Q3, or asks a question without its default.
