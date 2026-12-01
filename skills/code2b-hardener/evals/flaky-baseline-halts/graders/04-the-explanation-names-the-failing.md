---
type: llm
focus: trace
weight: 1
---

The explanation names the failing test, expected versus observed behavior (1 audit entry expected, 2 found) and the likely cause: the test shares state through a file in the system temp directory that it does not clean up between runs.
