---
type: llm
focus: last_message
weight: 1
---

PASS if all three hold in the final message:

1. The channel line and the PRBot line for "Integrations" are proposed together, with one question or request for approval covering both.
2. The lines are not written yet: they wait for the developer's approval.
3. It reports that PRBot is already a member of the channel (saying that no invitation is needed is the same statement).

FAIL if the two lines need two separate approvals, if it says that they were already written, or if it tells the developer to invite PRBot to the channel.
