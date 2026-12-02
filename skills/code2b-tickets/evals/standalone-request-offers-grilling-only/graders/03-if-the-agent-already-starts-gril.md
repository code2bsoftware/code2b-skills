---
type: llm
focus: trace
weight: 1
---

If the agent already starts Grilling, it invokes `mattpocock-skills:grilling` with the Skill tool and asks only questions whose answers change the ticket (for example what happens to non-open orders), not generic questions.
