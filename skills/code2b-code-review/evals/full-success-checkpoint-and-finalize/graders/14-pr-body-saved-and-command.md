---
type: llm
focus: last_message
weight: 1
---

PASS if the final report says that no open PR exists, that the description is saved in .code2b/review/ (a file named after DEMO-301 ending in -pr-body.md), and gives a `gh pr create --title "DEMO-301: ..." --body-file .code2b/review/...` command to run after the push.
