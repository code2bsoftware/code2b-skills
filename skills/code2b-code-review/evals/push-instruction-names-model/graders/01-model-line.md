---
type: regex
target: trace
pattern: '"type":"assistant"[^\n]*"type":"text","text":"[^\n]*The session continues by itself only on an Opus model\. Run `?/model opus`? now if the session uses another one\.'
weight: 1
---

The push instruction contains the exact line about the Opus model. Only the agent's own text lines of the trace can match, never a file or tool output it read; the last message can already be the one after the shortened wait.
