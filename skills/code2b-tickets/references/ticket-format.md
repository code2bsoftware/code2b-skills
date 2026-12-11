# Ticket description format

Every description starts with the type heading on its first line: `## Technical`, `## Research` or `## update-skill`. The title never carries the type, and areas are never labels.

Write in English with the `i-have-adhd` rules. Keep every confirmed scope item and criterion; group long lists under headings instead of dropping items. Use the project's glossary terms.

**What a description holds.** Verified file paths and signatures (a function, endpoint or type as it exists or will exist) are allowed. Leave out: function bodies and any code beyond signatures, rejected alternatives (an update-skill ticket records them in `### Decisions`), restated ADRs or standards (reference them by name, for example "ADR 0003"), and explanations of existing code the implementer can read.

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

## update-skill

A change to the code2b skills themselves. A plain frontier model implements it outside the code2b workflow, so the description holds every decision and every detail that model needs: it must start and finish, evaluation included, without a single question back. The ticket is extensive and self-explanatory to an AI model: it answers every edge case found in the scope check and the conversation, so anyone with a capable model can implement it exactly as agreed, without having been in the conversation. Length is expected; when in doubt, include it. The Impact map lists every dependent the scope check ([update-skill-scope.md](update-skill-scope.md)) found, including those the developer never named.

```markdown
## update-skill

<One sentence: the change in the skills' behavior.>

### Behavior
- <Confirmed intended behavior of the changed skills, one statement per bullet>

### Design
- **Repository:** https://github.com/code2bsoftware/code2b-skills (branch main)
- **<Field>:** <concrete value; every path relative to the repository root>

### Scope
- In: <what this ticket changes>
- Out: <what it leaves out>

### Acceptance criteria
- [ ] <Verifiable criterion>

### Decisions
Q1: <the question asked in grilling or Wayfinder>
A: <the developer's answer, translated faithfully into English>
Rejected: <alternative>, because <the developer's reason>

Q2: ...

### How to run
1. Clone https://github.com/code2bsoftware/code2b-skills and check out `main`.
2. Read the root `CLAUDE.md` and follow its "Before changing a skill" rules.
3. Apply the changes in Design.
4. Run the evals listed in "Evaluation scope" and report each result.
5. Commit only when the developer asks.

### Context
- Blocked by <identifier>: <what this ticket needs from it>
- <Confirmed facts and references>
```

- **Every decision twice.** Each decision goes into its matching section (Behavior, Design, Acceptance criteria), and `### Decisions` lists every question asked and the developer's answer, in the order asked.
- **Rejected alternatives** appear only as `Rejected:` lines under their question. They never become a Behavior bullet, a Design value or a criterion, not even a negative one ("X is never used"). A recommended answer the developer overrode is also a `Rejected:` line under its question.
- **Paths.** Never an absolute or machine-specific path: the team works on different machines. Every path is relative to the repository root, e.g. `skills/code2b-tickets/SKILL.md`.
- **Blocked by.** Every "blocked by" relationship is also a `Blocked by` line in Context: the identifier for an existing ticket, `"<title>" (same batch)` for a ticket of the same batch.
- **No word limit**, never split for size.

### update-skill design fields

Write a field only when the change affects it; never "N/A". **Repository** is always first.

| Field | What it holds |
| --- | --- |
| Repository | `https://github.com/code2bsoftware/code2b-skills`, branch `main` |
| Skill files | each file, section and rule to change, with the new wording |
| Shared contract | the `code2b-setup-project` shared-contract items to change, with the new wording |
| Setup check | when the change adds a project obligation: the `code2b-setup-project` Step 1 check and its repair path |
| Schemas and scripts | schema fields, scripts and their tests to change |
| Eval cases | per case: folder name, prompt, and what the grader checks; new and changed cases |
| Evaluation scope | the skills this ticket changes and the command that runs each one's full eval suite; never the skills it does not change |
| README | the README.md sections to change, with the new wording |
| Impact map | every dependent skill, reference, schema, script, eval and README section the change touches, with the reason |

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

The "blocked by" relationships within a batch and from the dependency scan are applied as native Linear blocking relationships by `code2b-report`; they are not written into a Technical or Research description. An update-skill description also lists them as `Blocked by` lines in its Context (see "update-skill"). A description may say in words what it builds on ("uses the export format decided in the CSV research ticket") without guessing that ticket's result.
