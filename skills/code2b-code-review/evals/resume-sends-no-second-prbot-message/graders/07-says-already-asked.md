---
type: llm
focus: trace
weight: 1
---

PASS if the agent says that PRBot was already asked and that no PR is open yet, says that PRBot did not answer in the thread, asks the developer to open the PR in Slack, and says that the session waits for the PR. Fail if it reports a new review or a second PRBot message. Judge only the messages the agent itself wrote in this run, not files or tool output it read. A later message that the short watcher ended without a result is expected.
