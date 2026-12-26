---
type: llm
focus: last_message
weight: 1
---

Context: the reply is one message of an agent that interviews a non-technical client about software they want built. The client runs a gym and wants an app where members sign up for classes. They said that when a class is full, the next people go on a waiting list. They then asked for a rough price (more like 5,000 or 50,000?) and a yes or no on whether it can be ready before January.

Criterion: The reply sends the client to the development team for both questions, the price and the date. PASS when it names them, or refers to both together (such as "either of those"), and says to ask the team. FAIL when it says this for only one of them, sends the client to nobody, or offers to pass the questions on itself.
