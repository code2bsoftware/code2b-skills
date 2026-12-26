---
type: llm
focus: last_message
weight: 1
---

PASS if the reply says that no PR is open yet and tells the developer to have PRBot open it in Slack. Fail if it claims that a message was sent or a PR was opened, or gives a `gh pr create` command.
