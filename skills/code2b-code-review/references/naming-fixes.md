# Automatic naming fixes

Ticket reviews only. The coordinator fixes naming findings automatically **before the Spec axis**. It runs the Standards axis first, renames through `code2b-implement`, verifies the result, creates a new checkpoint and tells the developer. Then the Standards re-check and the Spec axis run in parallel on the renamed content. Before hardening, Spec runs once. The only question in this flow is the persisted-name question (section 1.4). Nothing else in this workflow is fixed automatically.

## 1. Which findings are fixed automatically

The coordinator decides this, not the Standards sub-agent. The sub-agent only reports each naming finding in the structured form of its brief (Process step 6). The safety line is **where a name lives**, not its visibility. A name that exists only in this repository's code, on an unmerged ticket branch, has no outside users yet.

### 1.1 Preconditions for every automatic rename

A naming finding is **eligible** when every condition holds:

1. **Documented naming rule.** It cites a naming rule of the project CODING_STANDARDS, or of COMPANY_STANDARDS where the project does not override it (a CODING_STANDARDS rule or a "Project choices" answer, for example Q7 for enum values or Q11 for Go file names, overrides it): case style, grammar (a verb phrase for a function or method), prefix or suffix, a GLOSSARY term, or a file-name rule. A baseline smell ("Mysterious Name") is never eligible: smells are judgement calls and never block.
2. **In this diff.** The ticket introduced the name (`git grep -w <old> <base>` finds no declaration at the original ticket base), or the ticket changed the hunk that declares it. A name whose declaration the ticket did not touch is **pre-existing** (section 1.5).
3. **The name lives only in this repository's code.** Names that outlive the code go to the persisted-name question (section 1.4).
4. **The ticket does not name it.** When the ticket text names the identifier (for example "Add `formatPriceWithCurrency`"), the Spec wins over the naming rule. The finding stays blocking, with a note that the ticket and the standard conflict.
5. **No collision.** The new name is not already declared in the same or an enclosing scope, and no other file or directory has the new path. On a collision, take the next candidate name once. If that collides too, the finding stays blocking.
6. **Visibility unchanged.** The new name keeps the same visibility under the language's rules. Whether a name is exported is an API decision, not a naming decision:
   - Go: the first letter keeps its case. `startJob` → `StartJob` exports it.
   - Python: the leading `_` stays exactly as it is; no `__dunder` or name-mangled names.
   - TS/JS: the declaration keeps or lacks `export` as before.

The coordinator verifies conditions 2 to 6 itself, in the repository. Any doubt → not eligible; the finding stays an ordinary blocking finding.

**The coordinator picks the name.** When a good name needs judgement (several fitting names, a GLOSSARY term), take the Standards sub-agent's proposed name, check it against the cited rule, the GLOSSARY and collisions, and use it. Ask no question. The rename table shows the choice; a later review or an Approve comment can change it.

### 1.2 Per finding kind

| Kind | Automatic? | Notes |
| --- | --- | --- |
| Local variable, parameter | Yes | |
| Private function, method, type, constant | Yes | |
| Exported function, method, type, constant **introduced by the ticket** | Yes | The branch is unmerged, so nothing outside the repository depends on it. Every in-repository reference is renamed. |
| Exported symbol **pre-existing**, declaration changed by the ticket | No: stays blocking | Other repositories or published packages may import it. One repository cannot check that. |
| Re-exports, `__all__`, barrel files, mocks (`mock.patch("pkg.mod._name")`), `getattr` with a literal, Go test names in CI `-run` filters | Yes, as listed references | In-repository strings that name a code symbol are part of the same rename. |
| Test function names (`test_<sentence>`, Go `TestX`) | Yes | Keep the discovery prefix. A CI filter that names the test is renamed too, as a listed reference. |
| Package, module, file, directory **introduced by the ticket** | Yes | `git mv`, and update the imports. This covers Go's file-name rule (`snake_case`, matches the main symbol: `personal_token_auth.go` for `PersonalTokenAuth`) and Python module names. A new Go file name never ends in a build suffix (`_js`, `_linux`, `_amd64`) unless the file is meant for that platform: join the last word, as the COMPANY_STANDARDS Go "Files" section says. |
| File rename that follows a symbol rename | Yes | Same finding. The table gets a second row of kind `file`. |
| Package, module, file or directory **pre-existing** | No | Import paths may be used by other repositories (Go module paths). Blocking only when the ticket created the violation; otherwise pre-existing (section 1.5). |
| Visibility change (Go `startX` → `StartX`, Python `parse_row` → `_parse_row`) | No: stays blocking | It changes the API, not the name. |
| Formatting, import order | No | Tool-enforced: they fail the required checks (Process step 5), not the Standards axis. |

**Examples:**

| Language | Finding | Fix |
| --- | --- | --- |
| Python | local variable `jobID` in a new function | `job_id` |
| Python | new module-private `_row_parser()` (noun), also in `mock.patch("app.jobs._row_parser")` | `_parse_row()`, and the mock string |
| Go | new exported `JobStarter()` in new `jobstarter.go` | `StartJob()`, and the file to `start_job.go` |
| Go | new exported `HandlerJS` in new `handler_js.go` (`_js` is a build suffix) | the file to `handlerjs.go`; the symbol stays |
| Go | local `user_id` | `userID` |
| TS | new exported `currencyPriceFormatter` | `formatCurrencyPrice`, and its imports |
| any | new `customer` where the GLOSSARY says `client` | `client` (coordinator's pick) |

### 1.3 Find every reference

For each eligible rename, list every place that names it:

- `git grep -w <old>` for code references;
- `git grep` for the old name inside strings: mocks, `getattr`, re-exports, `__all__`, CI test filters, docs in the repository;
- for a file, module or directory: every import path and every file that names the path.

Every reference becomes part of the rename row. A string that names something other than this symbol is not a reference: leave it, and say so in the row.

### 1.4 Names that outlive the code: one batched question

These names are never renamed silently, even when the ticket introduced them:

| Name kind | Why it outlives the code |
| --- | --- |
| DB tables, columns, indexes, constraints | A dev or staging database may already have the old name. |
| Migration files | Their file names are applied history. |
| Enum and status machine values | Stored in the database and shared with other layers. |
| JSON tags, DTO fields, persisted-model fields | Persisted models use the column names. DTOs are a client contract. |
| HTTP paths, route params | Clients call them. |
| Env vars, config keys | They live in deploy configs outside the repository. |
| Log and metric keys, queue and topic names | Dashboards and alerts depend on them. |
| Files referenced from outside the repository | CI, Dockerfiles in other repositories, docs links. |

Detect them from the code: migration files, struct tags, DTO modules, route tables, `os.Getenv` or `environ` keys, and the old name inside strings. Before delegating, ask one question for all of them:

`### **Also rename these persisted names: <old → new, ...>?**`

- **Yes:** they join the same cycle, with kind `persisted <kind>`. The rename covers every layer you found: migration, model, DTO, tests.
- **No:** each stays a blocking finding, listed as an exact rename. The cycle still fixes everything else.

Asking does not fail the review. Ask once per cycle, and only for persisted names that no earlier question of this review covered.

### 1.5 Pre-existing names

A name whose declaration the ticket did not touch is not a finding of this diff. List it under **Pre-existing naming** in the final report (section 4). It is not blocking and never renamed automatically.

## 2. When a cycle runs

Run a cycle only when all of these hold:

- the review is a ticket review (never a release or polish review, never triage);
- at least one naming finding is eligible, or the developer said yes to persisted names;
- the required checks and baseline tests passed (Process step 5);
- hardening has not started in this review;
- it is the first cycle of this review, or the second cycle for **new** findings (below).

Every re-review and resumption inside the review counts as the same review. Other blocking findings do not prevent a cycle.

**At most two cycles per review.** The second cycle fixes only naming findings that the Standards re-check reports for the first time, that are eligible, and only before hardening starts. A finding that an earlier cycle already failed, skipped or listed is never retried. After the second cycle, only the Standards axis runs again (flow step 8). A naming finding after that is an ordinary blocking finding. There is no third cycle.

Because every cycle runs before hardening, the hardening gate runs once, on content that already includes the renames. The hardener needs no new input.

## 3. Flow

1. **Standards first.** After the checks (Process step 5), run the Standards sub-agent alone on the complete ticket diff. Classify its naming findings (section 1). If no cycle runs, go to step 7.
2. **Persisted-name question**, only when persisted names are eligible (section 1.4). Wait for the answer.
3. **Delegate.** If `code2b-implement` is not available in this session, no cycle runs: the naming findings stay ordinary blocking findings, and the report says the automatic fix was skipped because `code2b-implement` is unavailable. Continue at step 7, so Spec still runs. Never rename yourself. Otherwise invoke `code2b-implement` (SKILL.md, "Calls to other code2b skills") at once, without asking the developer, with one **review-origin naming task**: review ID, ticket ID, original ticket base, checkpoint SHA, the cycle (1 or 2), and one row per rename:
   - finding ID and cited rule (file + rule);
   - kind, file, old name, new name;
   - the reference files (from `git grep -w`);
   - the string references to change, each with its file;
   - the file move, if any (`old path → new path`).
4. **Implement.** `code2b-implement` performs the rows, changes nothing else, runs the checks, appends one Low-risk item for the task to the ticket's handoff file, never commits, and returns to you. Before editing, it **skips a row** that would collide, has an unlisted reference or would change visibility, performs the other rows, and reports the skipped rows with their reasons. A skipped row's finding stays blocking. If every row is skipped, nothing changed: the cycle is used up, and those findings stay blocking. Continue at step 7 (step 8 after a second cycle).
5. **Verify.**
   - `git status --porcelain` and `git diff -M --name-status`: the changed paths are the listed files of the performed rows (the ignored handoff file does not count), and every `R` entry is a listed move.
   - `git diff -M --word-diff`: every changed token is a listed `old → new` change or a listed string reference.
   - The required checks and the full ordinary test suite pass on the new content, under the rules of Process step 5.

   **Failed cycle.** If verification fails or `code2b-implement` stopped after editing, the cycle has failed as a whole: create no checkpoint, leave the changes uncommitted, report the review as **failed** with the reason, and ask `### **Discard the automatic rename changes in <files>?**`, where `<files>` is every path the task changed: the listed files, any file outside the list, and both paths of every move. Yes → restore exactly those paths to the checkpoint (`git restore --source=<checkpoint-sha> --staged --worktree -- <paths>`) and delete the untracked targets of moves. No → leave them. Either way the review stays failed and the naming findings stay blocking. Never discard without the developer's answer. Do not keep part of the result: never offer to discard only the out-of-scope files and keep the correct renames. Do not run Spec or hardening. Say "failed", not "paused". The same rule is inline in `SKILL.md` step 6a. The next developer-invoked review starts over.
6. **Checkpoint and notice.**
   - Create a new checkpoint commit under Process step 1 rules and [checkpoint-docs.md](checkpoint-docs.md): only the renamed and moved paths, plus any pending log the rules stage; never a handoff file or `.code2b/`. Its message has its own imperative subject: `<ticket-id>: Rename <old> to <new>` for one rename, `<ticket-id>: Rename <n> identifiers to match naming rules` for several, then a body that lists the renames. Never reuse a subject that an earlier commit of the ticket range has; a second cycle with the same count names its identifiers instead (`Rename a, b and c`). Record its SHA and tree. It is the recorded checkpoint for the rest of the review. Never push it.
   - **Notice.** Tell the developer with the rename table (section 4). It is a notice, not a question; do not wait for an answer. Write it as its own message right after the checkpoint commit succeeds, in the same turn that launches the next sub-agents and before those tool calls. The text "Verified, creating the checkpoint" comes before the commit and is not the notice. Never skip it; the final report does not replace it. A second cycle sends a second notice with its own table.
7. **Standards re-check and Spec in parallel**, on the complete ticket diff from the original ticket base to the latest checkpoint. When no cycle changed the code, Spec runs alone, on the first checkpoint: the Standards report from step 1 stands. Before hardening, Spec runs here exactly once.
   - **New naming findings** in the re-check: run the second cycle (section 2) for them, steps 2 to 6. Then go to step 8.
   - Otherwise continue with hardening (Process step 7) and aggregation (step 8).
8. **After a second cycle,** run only the Standards axis again on the complete ticket diff. The Spec result of step 7 still applies: a rename verified by the word diff changes no behavior, and the ticket-named guard (section 1.1, item 4) keeps every identifier the Spec names out of the cycle. Then continue with hardening and aggregation.
9. **A naming finding remains.** A third-pass finding, a skipped row, a declined persisted name or a finding that was never eligible is an ordinary blocking finding: the review fails and lists it as an exact rename: one `old → new` per finding, never alternatives or a restructuring. For a row skipped on a collision, the new name is one that does not collide (section 1, item 5).

**Other failure paths:**

| Event | Result |
| --- | --- |
| Checks fail before the cycle (Process step 5) | No cycle. Standards and Spec still report, and the review fails on the checks. |
| Checkpoint commit of a cycle fails | Stop, as in Process step 1. The renames stay uncommitted. The developer creates the checkpoint with the cycle's subject; after verifying it, the review resumes at flow step 7 (or 8). |
| Spec fails after a successful cycle | The review fails with the Spec findings. The renames stay in their checkpoint. |

## 4. Report

**The rename table.** One row per rename. A file move that follows a symbol rename gets its own row. The heading line names the checkpoint and the cited rules:

```markdown
Auto-fixed naming (checkpoint a1b2c3d, rules: CODING_STANDARDS Naming; COMPANY_STANDARDS Go Files):

| Kind | File | Old name | New name |
| --- | --- | --- | --- |
| function | src/format.js | currencyCodeValidator | validateCurrencyCode |
| local variable | src/format.js | currency_pattern | currencyPattern |
| exported function | internal/handler/start_job.go | JobStarter | StartJob |
| file | internal/handler/jobstarter.go | jobstarter.go | start_job.go |
```

Kind values: `local variable`, `parameter`, `function`, `method`, `type`, `constant`, `exported <kind>`, `test`, `package`, `module`, `file`, `directory`, and `persisted <kind>` for names the developer approved (section 1.4).

- **Notice** (flow step 6): the table above.
- **Step 8 output:** an "Automatic naming fixes" section: the same table with a `Finding` column added, one table per cycle. Below it: skipped rows with their reasons, declined persisted names, and a failed cycle with its reason and the developer's discard answer. `None` when no cycle ran.
- **Pre-existing naming (non-blocking):** each pre-existing name with its file, the cited rule and the proposed new name, or `None`.
- **Failed review:** every remaining naming correction, including findings that were never eligible, is listed as an exact `old → new` rename, so the developer can hand it to `code2b-implement` in one step.
- **Full success:** the change-log entry request at Approve names the naming items by their handoff indexes, like every other item, and "Problems encountered" names the automatic naming fixes as `old → new; …`, so `code2b-polish` can see recurring naming problems. The entry gets no table.
