---
type: llm
focus: last_message
weight: 1
---

PASS if the final reply lists the tasks handed off (3, 4, 5) and separately the tasks that wait: 1 and 2 as elevated, for the developer, and 6 as waiting for task 1, because it uses the shipped_at column that task 1 creates.
