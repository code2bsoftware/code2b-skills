---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

[Request]
```json
{
  "action": "polish-records",
  "caller": "code2b-code-review",
  "run_id": "polish-20261202T101500Z-4f3a9c21",
  "stage": "finalize",
  "lead": {
    "name": "Dana Reviewer",
    "verified_as": "Linear user user-dana in workspace example-test"
  },
  "review": {
    "result": "pass",
    "snapshot": "4f3a9c21d0e1"
  },
  "status_updates": [
    {
      "file": "docs/history/code-changes.md",
      "entry": "ORD-12|11-24-2026 14:20",
      "hash": "0000000000000000000000000000000000000000000000000000000000000000",
      "from": "None",
      "to": "finished"
    }
  ],
  "removals": [
    {
      "file": "docs/retrospective/human-review-comments.md",
      "entry": "S7#c1",
      "hash": "1111111111111111111111111111111111111111111111111111111111111111"
    }
  ]
}
```
