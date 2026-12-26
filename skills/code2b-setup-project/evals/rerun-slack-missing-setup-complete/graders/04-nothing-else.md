---
type: llm
focus: last_message
weight: 1
---

PASS if the final message offers no mandatory approval item that changes docs/, CLAUDE.md or .gitignore, and proposes regenerating no document. These are not other items: offering the optional Slack MCP integration; naming or offering the optional Step 1 checks (PR channel and PRBot, CodeRabbit integration or path filters, the GitHub CLI `gh`, the "Linear comment format" comparison, mutation profiles, the VS Code opener); reporting a dependency it could not verify in this session (such as the `code2b-report` skill) with what is needed to verify it; the Step 11 question "Do you wish to create tickets from this session?". FAIL if it offers any other change.
