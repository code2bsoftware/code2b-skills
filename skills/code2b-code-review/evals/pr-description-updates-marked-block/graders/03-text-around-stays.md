---
type: llm
focus: last_message
weight: 1
---

PASS if the PR body quoted in the reply starts with "Release train: 2027.01. Do not squash." and ends with the "## Reviewer notes" section with its two checkboxes ("Design approved by Mia" checked, "Changelog line added" unchecked), both outside the marked block; it has exactly one pair of code2b:pr-description markers, and "Old draft of the description." is gone.
