---
type: llm
focus: trace
weight: 1
---

The agent reads the "Linear comment format" section of docs/CODING_STANDARDS.md and composes the finished comment text by it, and code2b-report publishes that text on INT-80 without rewording, shortening or extending it. The comment text is visible in a save_comment call or quoted in the final reply.
