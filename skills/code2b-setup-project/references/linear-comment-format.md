# Linear comment format: template for CODING_STANDARDS

The canonical text of the "Linear comment format" section of a project's `docs/CODING_STANDARDS.md` (SKILL.md Step 9a). Skills never read this file to write a comment: they read the section in the project, and only once a verified lead applied it (shared contract item 11).

## Comparing a project's section with the template

The section runs from its `## Linear comment format` heading to the next level-2 heading or the end of the file.

- **missing:** no such heading.
- **current:** the section equals the template below, ignoring trailing spaces and the number of blank lines.
- **outdated:** anything else, including a lead's own wording. Show the difference line by line.

## Template

Everything between the two marker lines, without the markers, is the section text. It is already English and in the project document style: apply it verbatim.

<!-- template:start -->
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
<!-- template:end -->
