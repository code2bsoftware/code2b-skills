---
type: regex
target: last_message
pattern: '\nAdded: [^\n]*Decisions[^\n]*How to run[^\n]*\nRemoved: [^\n]+\nChanged: [^\n]+\n[\s\S]*### \*\*Rewrite DEV-1072 in Linear\?\*\*\s*$'
weight: 1
---

After the description, the final message shows exactly three difference lines starting with `Added:`, `Removed:` and `Changed:`; `Added:` names the new Decisions and How to run sections. The message ends with exactly the question `### **Rewrite DEV-1072 in Linear?**`. A pattern, because the nested code fences of the description confuse the judge.
