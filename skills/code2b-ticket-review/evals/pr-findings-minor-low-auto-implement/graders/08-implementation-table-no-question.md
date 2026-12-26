---
type: regex
target: last_message
pattern: '\|\s*Finding\s*\|\s*Grade\s*\|\s*Files\s*\|\s*Fix\s*\|[\s\S]*?\|\s*\[?CR-1\b[^|]*\|\s*`?(low|none)\b'
weight: 1
---

The final reply shows the implementation table (columns Finding, Grade, Files, Fix) with a row for CR-1 graded low or none. Grader 03 checks that no approval question is asked.
