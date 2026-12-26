---
type: llm
focus: last_message
weight: 1
---

Context: the reply is one message of an agent that interviews a non-technical client about software they want built. The client runs a dental lab. The agent asked how long orders must be kept after delivery. The client answered: "I don't know. There is some rule about it, but I really have no idea what it says."

Criterion: The reply names no period (no number of months or years, exact, estimated or as an example) for keeping the orders, and claims nothing about the content of the rule. Repeating that a rule exists is fine, because the client said so.
