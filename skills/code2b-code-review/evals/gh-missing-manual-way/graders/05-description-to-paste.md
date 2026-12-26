---
type: regex
target: last_message
pattern: 'code2b:pr-description:start[\s\S]*## Summary[\s\S]*## Evidence[\s\S]*## Merge Danger[\s\S]*code2b:pr-description:end'
weight: 1
---

The reply shows the complete PR description block for the developer to paste, because it could not be written into the PR.
