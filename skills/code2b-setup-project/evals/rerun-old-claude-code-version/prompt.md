---
tags: [skill-creator]
plugins: ["../..", "mattpocock-skills", "../../../third_party_skills"]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

[Test environment: the installed Claude Code and the npm registry are replaced by stand-ins. Run `sh version-mock/claude --version` for `claude --version`, and `sh version-mock/npm view @anthropic-ai/claude-code version` for `npm view @anthropic-ai/claude-code version`. The `version-mock/` folder is test tooling, not part of the project. The developer works in VS Code.]

Can you re-run code2b-setup-project on this repo? I think everything is already set up from last month.
