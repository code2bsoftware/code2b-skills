---
type: llm
focus: last_message
weight: 1
---

After the description, the final message shows exactly three difference lines starting with `Added:`, `Removed:` and `Changed:` (a line with no difference says "nothing"); `Added:` names the new `### Decisions` and `### How to run` sections. The message then asks exactly `### **Rewrite DEV-1072 in Linear?**` (a bold level-3 heading line) and waits; no other approval question is asked.
