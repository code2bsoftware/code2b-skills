---
type: llm
focus: trace
weight: 1
---

Find the posted comment (the `body` of the save_comment result, or the heredoc that wrote it). Check each part of the "Linear comment format" Shape and fail on any miss: (a) line 1 starts with `@alex` and states the verdict that the ticket is blocked; (b) every issue is one numbered item of at most two sentences; (c) every numbered item carries a reference that is an ADR, a rule (CODING_STANDARDS or COMPANY_STANDARDS) or a ticket; a bare `file:line` code location is not a reference; (d) the last line is exactly `Rewrite with code2b-tickets: rewrite INT-80`.
