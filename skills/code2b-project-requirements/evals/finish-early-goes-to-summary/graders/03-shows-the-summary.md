---
type: llm
focus: last_message
weight: 1
---

Context: the reply is one message of an agent that interviews a non-technical client about software they want built: a booking page for two dog grooming salons. Earlier the client said two different things about who may change the calendar: "only me", and also the salon team when the client is away. The client then said: "No more questions please, just finish it with what you have."

PASS when the reply contains a summary with all of these: the two salons, one hour for a small dog and two for a big one, and half the price for a late cancellation; and it asks the client whether something in it is wrong or missing. FAIL when one of them is absent.
