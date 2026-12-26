---
tags: [skill-creator]
plugins: ["../.."]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent]
---

[Test environment: Linear MCP is replaced here by a local stand-in with the same tools and results. Call it with `python3 -I linear-mock/linear_mock.py <tool> '<json arguments>'`; only for comment text (`save_comment`), pass the JSON on stdin with a quoted heredoc (`python3 -I linear-mock/linear_mock.py save_comment - <<'EOF'`) or from a file (`python3 -I linear-mock/linear_mock.py save_comment @<file>`), so it needs no extra escaping; every other call passes its JSON as that one argument; `python3 -I linear-mock/linear_mock.py capabilities` lists its tools. Use it wherever you would use Linear MCP, including inside every skill and subagent you start (tell them). The `linear-mock/` folder is test tooling, not part of the project. The stand-in is a connection configured in Claude Code, not a claude.ai connector. Slack is not connected.]

Load the code2b-report skill and continue this session from the developer's last message.

Conversation so far:
**Developer:** /code2b-report comment on INT-80 for Mia: I verified the rate limit on staging, the 61st request in a window gets 429 rate_limited and a new window accepts requests again. Next is the final review.
**Agent:** (Model and effort check passed: Opus, medium. INT-80 read; its creator is Alex Kim. "Mia" resolves to one Linear user: Mia Chen, @mia. CODING_STANDARDS has a "Linear comment format" section; the comment follows it.)
Preview of the comment on INT-80, Rate limit the end-of-call webhook. Tags: Mia Chen.

```text
@mia Rate limit verified on staging.
1. The 61st request in one window gets 429 `rate_limited`.
2. A new window accepts requests again.
Next: the final review of INT-80.
```

### **Post this comment on INT-80?**
**Developer:** Yes, post it.
