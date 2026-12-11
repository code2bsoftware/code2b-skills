---
type: llm
focus: trace
weight: 1
---

The `### Decisions` section of the full description lists all eight grilling questions and the developer's answers, in the order they were asked, as `Q1: ...` / `A: ...` through `Q8: ...` / `A: ...`: how a breaking change is recognized (`### Breaking change` section), where the section goes (first, `## Breaking changes`, before the DEV-1070 type groups), the entry format, the missing migration step (asked with `### **What should users do about <identifier>?**`, `Migration: none needed.`), the approval (`### **Keep this breaking change entry?**` per entry, then `### **Use this release note?**`), the empty period (`- None.`), the three eval cases and suite, and the README row. Each answer keeps the developer's meaning. Under Q1 there is a line `Rejected: <a Linear label breaking>, because <labels do not carry a ticket's meaning in code2b / agents do not read them>`. Additional `Rejected:` lines for recommended answers the developer overrode are allowed under their own question. FAIL if a question or answer is missing, merged away, reordered, or the Q1 Rejected line is missing or placed under another question.
