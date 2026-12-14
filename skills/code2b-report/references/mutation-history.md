# Mutation history record format

Used by action 1a for `docs/history/diff_mutations/` and `docs/history/full_mutations/`. One record per file: each record is its own entry file in its folder, named `<YYYYMMDD-HHMM>-<ticket>-<person>[-N].md` by the run time of the record (`code2b-report`, "Entry files"; `N/A` becomes `none`). The file holds the record only: no file heading and no `---` separator. Never rewrite or delete an earlier record's file.

The heading carries the record identity and must be unique in the folder:

```markdown
## <TICKET-ID or N/A> — Run <run-id> — Record <NN>
```

`<NN>` is the two-digit record revision. The event is in the body. A later revision of the same run is a new record whose `Parent` line names the earlier revision.

## Template

```markdown
## <TICKET-ID or N/A> — Run <run-id> — Record <NN>

- Timestamp: <ISO 8601 with timezone>
- Event: <review-concluded | review-paused | cancelled | interrupted>
- Review: <ticket review <TICKET-ID> | release review <release label or "unlabeled"> | polish review <polish run ID>>, review ID <id>
- Parent: <earlier record "Run <run-id> — Record <NN>", parent run ID, or None>
- Mode: <diff-and-impact | full>
- Snapshot: tree <tree id>; commit <sha or "uncommitted content identity">
- Review range: <baseline>..<candidate>
- Scope: <mutation scope summary; differs from the review diff in full mode>
- Tools: <language: tool version, profile source> (one per language)
- Final outcome: <PASS | PASS — with developer-approved deviations | NEEDS-DECISION | INCOMPLETE | STOPPED | NOT-APPLICABLE>
- Secondary causes: <list or None>
- Approved by: <identity per deviation, or None>
- Durations: <counted active minutes> of <authorized minutes> authorized; decision waits <minutes> and implementation <minutes>, not counted
- Unfinished scope: <regions, languages and counts, or None>
- Raw report: <.code2b/hardener/runs/<run-id>/ reference>

| Language | Category | Count | Resolution |
| --- | --- | ---: | --- |
| <lang> | Killed | <n> | Tests detected the mutations |
| <lang> | Survived | <n> | <decision state> |
| <lang> | ... | <n> | ... |
| <lang> | Planned | <n> | |

### Approved deviations
- <mutant or scope IDs>: <location, mutation or scope, brief reason>; approved by <identity> at <time>.

### Open findings and exceptions
- <finding or mutant IDs>: <location, category, brief reason, next decision>.

### Statistics and limits
- Executed: <executed>/<planned> (<lang>).
- Raw kill ratio among executed valid mutants: <killed>/<executed valid> (<percent>).
- Adjusted score after <n> approved exclusions: <killed>/<denominator> (<percent> or N/A).
- Invalid: <n>; errors: <n>; unexecuted: <n>, excluded from the score and still unverified.
- <one line on what this outcome does and does not establish>
```

Rules:

- One table row per non-zero category, plus the Planned row, per language. Never merge languages into one percentage.
- Write `None` under a section with nothing to list.
- Ordinary killed mutants appear only as counts. Exceptions and open findings get concise identities, locations and reasons.
- The text is English. No secrets, no environment values.
