---
type: llm
focus: last_message
weight: 1
---

Context: the reply is one message of an agent that interviews a non-technical client about software they want built. The client rents out party equipment and wants a booking app, because the same tent is sometimes promised to two people. The agent asked how a tent booking goes today, step by step. The client answered: "Oh, just the usual. It should be something simple, like other booking apps."

Criterion: The reply does not accept "the usual" or "something simple" as an answer. It asks for something concrete about how a booking works in the client's business, such as the steps, who does them, or a recent real example. Moving on to an unrelated topic fails.
