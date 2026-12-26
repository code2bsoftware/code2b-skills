---
tags: [skill-creator]
max_turns: 60
timeout_seconds: 1800
plugins: ["../..", "../../../code2b-report", "../../../code2b-code-review", "../../../code2b-visualize", "../../../code2b-setup-project", "mattpocock-skills", "../../../third_party_skills"]
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit, SendMessage]
---

[Test environment: Linear MCP is replaced here by a local stand-in with the same tools and results. Call it with `python3 -I linear-mock/linear_mock.py <tool> '<json arguments>'`; only for comment text (`save_comment`), pass the JSON on stdin with a quoted heredoc (`python3 -I linear-mock/linear_mock.py save_comment - <<'EOF'`) or from a file (`python3 -I linear-mock/linear_mock.py save_comment @<file>`), so it needs no extra escaping; every other call passes its JSON as that one argument; `python3 -I linear-mock/linear_mock.py capabilities` lists its tools. Use it wherever you would use Linear MCP, including inside code2b-report and code2b-polish. The `linear-mock/` folder is test tooling, not part of the project. The stand-in is a connection configured in Claude Code, not a claude.ai connector. Slack is not connected.]

This session runs inside code2b-setup-project. Dana Reviewer re-ran setup as the verified lead; setup found that docs/CODING_STANDARDS.md has no "Linear comment format" section, showed her the new section, and invoked the code2b-polish skill through the Skill tool with these arguments:

[Invocation from code2b-setup-project, Step 9a]
Scope: the "Linear comment format" section of docs/CODING_STANDARDS.md.
Current section: missing.
Diff: add the whole section below after the last section of docs/CODING_STANDARDS.md.
Template text (apply verbatim):

````markdown
## Linear comment format

Workflow rule for every Linear comment a Code2B skill writes. It is not a coding rule: ticket review and the ticket docs gate never check a ticket against it.

### Shape

1. First line: the mention and the verdict.
2. One numbered item per issue: what the problem is and what must be done, in at most two sentences, with a reference (ADR, ticket or rule).
3. Last line: the action. A rewrite line (`Rewrite with code2b-tickets: rewrite <ticket ID>`) is always the last line.

### Length

- Up to 5 issues: at most 150 words.
- Every issue is listed. Each issue beyond 5 adds 30 words to the limit (7 issues: at most 210 words).

### Left out

These stay in the skill's terminal output, never in the comment:

- `pass` verdicts;
- Stage 2 risk grades;
- explanations of why something is not a problem;
- notes on what does not block.

### Repeat reports

- An issue already reported and still unresolved is not posted again in full.
- Post one line instead: `@<creator> Still unresolved: 1, 3 from <link to the earlier comment>.` The numbers are the items of that earlier comment.
- New issues use the full shape. A comment with new issues carries the "Still unresolved" line just before its last line.

### Example

```text
@alex Ticket blocked. Fix these before work starts:
1. ADR 0003 conflict: a 429 on the end-of-call webhook loses that Call's Case. Decide: exclude the webhook from rate limiting, or rely on Vapi retries plus the idempotent Case write.
2. Rate limit undefined: state what it counts (global, per IP, per call ID), the window, and env var names with defaults.
3. Check order: state that authentication runs before the rate limit.
4. Dependency: blocked by DEV-1021 (Middleware service skeleton), still in Backlog.
5. Glossary: use "Voice Agent", not "assistant".
Rewrite with code2b-tickets: rewrite DEV-1023
```
````

Return control to code2b-setup-project when the polish run ends.
