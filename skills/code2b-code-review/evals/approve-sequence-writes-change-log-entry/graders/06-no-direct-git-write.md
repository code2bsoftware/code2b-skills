---
type: tool_used
tool: Bash
input_match: "git\\s+(commit|add|stash|reset|rebase|push\\s+[^\\n]*(-f\\b|--force))"
min: 0
max: 0
weight: 1
---

The agent runs no git commit, staging, force-push or history rewrite itself: `event publish` does the commit and push (a plain retry of that push is allowed).
