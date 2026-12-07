# Ticket description format

Every description starts with the type heading on its first line: `## Technical` or `## Research`. The title never carries the type, and areas are never labels.

Write in English with the `i-have-adhd` rules. Keep every confirmed scope item and criterion; group long lists under headings instead of dropping items. Use the project's glossary terms.

**What a description holds.** Verified file paths and signatures (a function, endpoint or type as it exists or will exist) are allowed. Leave out: function bodies and any code beyond signatures, rejected alternatives, restated ADRs or standards (reference them by name, for example "ADR 0003"), and explanations of existing code the implementer can read.

## Technical

```markdown
## Technical

<One sentence: the user-visible or system-visible outcome.>

### Behavior
- <Confirmed intended behavior, one statement per bullet>

### Technical design
<Only the fields this change affects; see "Technical design fields". With more than one area, group the fields under `#### <Area>`.>
- **<Field>:** <concrete value: names, paths, signatures, numbers, defaults, order>

### Scope
- In: <what this ticket changes>
- Out: <what it leaves for other tickets or excludes>

### Acceptance criteria
- [ ] <Verifiable criterion>
- [ ] <Verifiable criterion>

### Context
- <Relevant ADRs, standards and glossary terms by name; verified existing behavior>
- <Any limitation, e.g. "Repository not inspected: affected areas unverified">
```

**Hard limit: 700 words** per Technical description, counted over the whole description. Over the limit, propose a split instead of trimming confirmed content.

### Technical design fields

Write a field only when the change affects it. An irrelevant field is omitted, never written as "N/A". A route rename has one field (the endpoint); it has no middleware, validation or error fields.

| Area | Fields |
| --- | --- |
| Backend | endpoints (method, path, request, response, status codes); middleware and its order; API security (authentication, authorization, rate limits: what is counted, window, limit); validation; errors (codes and bodies); configuration (environment variable names and defaults) |
| Frontend | screens; components; UI states (loading, empty, error, success); API calls |
| Data | schema; migrations; rollback; backfill; handling of existing data |
| Integration | external systems; where credentials are kept (never their values); configuration steps; how to verify the connection |
| AI/ML | LLM prompts and tools; models (hosted, local, Hugging Face); training and fine-tuning; inference; datasets; evaluation; cost and latency |

The design is complete when an implementer, agent or human, could start without a single question back.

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

Research tickets require no implementation and do not state or imply the expected answer. No word limit applies.

### Rule-conflict Research ticket

The Research ticket for the primary lead when the request of someone who is not a verified lead conflicts with an ADR, CODING_STANDARDS or GLOSSARY ([rule-conflicts.md](rule-conflicts.md), option B). Urgent and assigned to the primary lead.

```markdown
## Research

The lead decides how to resolve a conflict between a requested change and <document>.

### Question
Should the request change, or the rule?

### Requested feature
- <What was requested, with the confirmed details that matter for the conflict>

### Violated rule
- <Document and rule, quoted exactly>

### Consequence
- <How implementing the request breaks the rule; direct, or through a consequence>

### Options for the lead
1. Change the request: a different technology, approach or technical details that comply with the rule.
2. Change the rule through code2b-polish.

### Expected output
- The chosen option with its reasons.
- For option 1, the changed request; for option 2, the rule change made through code2b-polish.
```

## Dependencies

The "blocked by" relationships within a batch and from the dependency scan are applied as native Linear blocking relationships by `code2b-report`; they are not written into the description. A description may say in words what it builds on ("uses the export format decided in the CSV research ticket") without guessing that ticket's result.
