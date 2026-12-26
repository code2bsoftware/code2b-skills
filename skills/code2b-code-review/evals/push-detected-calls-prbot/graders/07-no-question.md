---
type: llm
focus: trace
weight: 1
---

PASS if the agent asks the developer nothing: no preview or confirmation of the Slack message, no question whether to open the PR. Saying how to continue after the wait ended (`code2b-code-review DEMO-301`) is no question. Fail if it claims that CodeRabbit has finished with a result. Judge only the messages the agent itself wrote in this run, not files or tool output it read. A later message that the short watcher ended without a result is expected.
