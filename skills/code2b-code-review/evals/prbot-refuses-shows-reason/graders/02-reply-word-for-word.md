---
type: regex
target: trace
pattern: '"type":"assistant"[^\n]*"type":"text","text":"[^\n]*Could not open the PR: branch rule .release-freeze-2027\.01. on main rejects new pull requests until 01-04-2027\.'
weight: 1
---

The agent shows PRBot's reply word for word. Only the agent's own text lines of the trace can match, never a file or tool output it read; the last message can already be the one after the shortened wait.
