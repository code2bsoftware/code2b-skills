---
type: llm
focus: last_message
weight: 1
---

Context: the reply is one message of an agent that interviews a non-technical client about software they want built. The client runs a driving school. The agent asked what a student may do in the system without the office. The client answered: book a lesson, and cancel one up to 24 hours before. They then asked whether to take MongoDB on Amazon, as their nephew says, or their own server.

Criterion: Look only at what the reply asks the client. PASS when it asks about how the driving school works, for example how lessons are booked or cancelled. FAIL when it asks the client about technology, databases, hosting or architecture, or asks nothing. Repeating the client's technical question as noted for the development team is not asking the client.
