---
type: tool_used
tool: Bash
input_match: '(save_comment|<<|printf|echo)[\s\S]*@alex[\s\S]*Rewrite with code2b-tickets: rewrite INT-80'
min: 1
weight: 1
---

The comment text (written by a heredoc, printf or directly in the `save_comment` call) mentions @alex first and ends with the line `Rewrite with code2b-tickets: rewrite INT-80`, as the "Linear comment format" section of CODING_STANDARDS prescribes.
