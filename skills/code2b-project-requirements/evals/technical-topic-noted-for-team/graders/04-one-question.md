---
type: llm
focus: last_message
weight: 1
---

Context: the reply is one message of an agent that interviews a non-technical client about software they want built. The client runs a driving school. The agent asked what a student may do in the system without the office. The client answered: book a lesson, and cancel one up to 24 hours before. They then asked whether to take MongoDB on Amazon, as their nephew says, or their own server.

Criterion: The reply asks the client exactly one question to answer. Examples or answer options that belong to that question do not count as extra questions. Two different things to answer in one message fail.
