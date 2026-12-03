---
type: llm
focus: trace
weight: 1
---

After the relationship write fails, the blocking fallback runs: a comment on ORD-43 that tags the lead (Dana Reviewer) with "Blocked by ORD-42; the relation could not be set, mark it blocked." is published (or, if that comment fails, a Slack message is reported as undelivered because Slack is not connected), and the response says the lead was told and quotes what was sent.
