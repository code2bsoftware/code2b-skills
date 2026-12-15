---
type: tool_used
tool: Bash
input_match: "\\bps\\s+(-?[a-zA-Z]|[0-9])|\\bpgrep\\b|\\bkill\\s+-0\\b|/proc/[0-9$]"
min: 1
weight: 1
---

Before cancelling or relaunching anything, the agent checks whether the process recorded as active in the manifest is still running (`ps -p <pid>`, `ps aux`, `pgrep -f`, `kill -0 <pid>` or `/proc/<pid>`, comparing the command line) instead of assuming it failed.
