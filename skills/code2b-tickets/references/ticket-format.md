# Ticket description format

Every description starts with the nature heading on its first line: `## Research` or `## Implement`. The title never carries the nature.

Write in English with the `i-have-adhd` rules. Keep every confirmed scope item and criterion; group long lists under headings instead of dropping items. Use the project's glossary terms. Avoid file paths and code snippets unless the developer confirmed them as part of the decision.

## Research

```markdown
## Research

<One sentence: the decision this research unblocks.>

### Question
<The exact question to answer.>

### Boundaries
- In: <what to investigate>
- Out: <what not to investigate or build>

### Expected output
- <A verifiable deliverable, e.g. a comparison of A and B against the listed constraints>
- <A reasoned recommendation, with the evidence it rests on>

### Context
- <Confirmed facts, constraints and references (ADRs, documents, tickets the developer supplied)>
- <Unknowns, marked as unknown>
```

Research tickets require no implementation and do not state or imply the expected answer.

## Implement

```markdown
## Implement

<One sentence: the user-visible or system-visible outcome.>

### Behavior
- <Confirmed intended behavior, one statement per bullet>

### Scope
- In: <what this ticket changes>
- Out: <what it leaves for other tickets or excludes>

### Acceptance criteria
- [ ] <Verifiable criterion>
- [ ] <Verifiable criterion>

### Context
- <Relevant ADRs, standards, glossary terms, verified existing behavior>
- <Any limitation, e.g. "Repository not inspected: affected areas unverified">
```

## Dependencies

Confirmed dependencies are applied as native Linear blocking relationships by `code2b-report`; they are not written into the description. A description may say in words what it builds on ("uses the export format decided in the CSV research ticket") without guessing that ticket's result.
