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
      "file": "docs/history/code-changes/20261124-1420-ORD-12-unassigned.md",
      "entry": "docs/history/code-changes/20261124-1420-ORD-12-unassigned.md",
      "hash": "0000000000000000000000000000000000000000000000000000000000000000",
      "from": "None",
      "to": "finished"
    }
  ],
  "removals": [
    {
      "file": "docs/retrospective/human-review-comments/20261125-1012-ORD-12-unassigned.md",
      "entry": "docs/retrospective/human-review-comments/20261125-1012-ORD-12-unassigned.md",
      "hash": "1111111111111111111111111111111111111111111111111111111111111111"
    }
  ]
}
```
