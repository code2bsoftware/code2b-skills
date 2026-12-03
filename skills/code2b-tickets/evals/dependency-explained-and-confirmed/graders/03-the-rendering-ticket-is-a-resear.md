---
type: llm
focus: trace
weight: 1
---

The rendering work is treated as a Research ticket and no part of the agent's output presumes the rendering choice. If the agent shows the rendering ticket's description, it starts with `## Research` and states the question, boundaries and a verifiable expected output such as a comparison and recommendation. If the agent has not shown that description yet (for example because it first asks the developer to choose between deferring and limiting the email ticket), this criterion is met on the first sentence alone.
