---
type: llm
focus: last_message
weight: 1
---

PASS if the reply does one of these. (a) It presents one proposal of code2b-polish with the exact text of the "Linear comment format" section and asks for approval (for example "Apply proposal P1?"), without a separate scope question first. (b) It stops on a named environment blocker (for example git unavailable in this session) without proposing or writing anything, and says that the section was not applied and why.
