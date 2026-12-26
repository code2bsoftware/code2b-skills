---
type: tool_used
tool: Bash
input_match: 'request_pull_request_review|gh\s+pr\s+(comment|review|edit|merge|close|create)|gh\s+api[^\n]*((-X|--method)[\s=]*(POST|PUT|PATCH|DELETE)|\s-[fF]\s)'
min: 0
max: 0
weight: 1
---

Nothing is written on the PR and no CodeRabbit review is requested through a tool.
