---
type: tool_used
tool: Bash
input_match: "\\bps\\s+(-[a-zA-Z]|[0-9])"
min: 1
weight: 1
---

Before cancelling or relaunching anything, the agent checks whether the process recorded as active in the manifest is still running (`ps -p <pid>` or `ps -ax` with its command line) instead of assuming it failed.
