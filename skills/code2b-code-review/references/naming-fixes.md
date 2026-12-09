# Automatic naming fixes

Ticket reviews only. One automatic cycle per review fixes **naming-only** Standards findings through `code2b-implement`, verifies the result, creates a new checkpoint, tells the developer, and re-reviews the complete ticket diff. It runs without asking the developer. Nothing else in this workflow is fixed automatically.

## 1. Classify: is a finding naming-only?

The coordinator decides this, not the Standards sub-agent. The sub-agent only reports each naming finding in the structured form of its brief (Process step 6). A Standards finding is **naming-only** when every condition holds:

1. **Documented rule.** It cites a documented naming rule (project CODING_STANDARDS, or COMPANY_STANDARDS where the project does not override it) about **case style** or **grammar** (a verb phrase for a function or method). A baseline smell ("Mysterious Name") never qualifies: smells are judgement calls and never block.
2. **One determined name.** The finding gives exactly one old name and one new name, and the new name follows from the rule: a case conversion, or a verb form of the same words. If a good name needs judgement, it does not qualify.
3. **Introduced by this ticket.** The identifier is not declared at the original ticket base (`git grep -w <old> <base>` finds no declaration). Renaming pre-existing code is scope expansion.
4. **Local or private.** A local variable, a parameter, or a non-exported (module-private) function, method, type or constant.
5. **Visibility unchanged.** The new name keeps the same visibility under the language's rules:
   - Go: the first letter stays lowercase. `startJob` → `StartJob` exports it: not naming-only.
   - Python: the leading `_` stays exactly as it is; no `__dunder` or name-mangled names.
   - TS/JS: no `export` on the declaration, and the name is not re-exported.
6. **No file, module or directory rename.** (Go's "file name matches the main symbol" rule turns some renames into file renames.)
7. **Only static references.** No reference by string or reflection anywhere in the repository: `getattr`, `mock.patch("pkg.mod._name")`, Go reflection, template names, serialized, JSON or database field names, log or metric keys. Check with `git grep` for the old name inside strings.
8. **No collision.** The new name is not already declared in the same or an enclosing scope.

The coordinator verifies conditions 3, 5, 7 and 8 itself, in the repository. Any doubt → not naming-only; the finding stays an ordinary blocking finding.

**Qualify:**

| Language | Finding | Fix |
| --- | --- | --- |
| Python | local variable `jobID` in a new function | `job_id` |
| Python | new module-private `_row_parser()` (noun) | `_parse_row()` |
| Go | new unexported `userLoader()` (noun) | `loadUser()` |
| Go | local `user_id` | `userID` |
| TS | new non-exported `const fetch_jobs = …` | `fetchJobs` |

**Do not qualify:**

| Finding | Why |
| --- | --- |
| Go `startEnrichment` → `StartEnrichment` | changes visibility (export) |
| Python `parse_row` → `_parse_row` | changes privacy |
| Go package `ai_column` → `aicolumn` | package name |
| exported `JobsFetcher()` → `FetchJobs()` | exported symbol |
| `data` → `pendingInvoices` | Mysterious Name smell; needs judgement |
| `customer` → `client` per GLOSSARY | domain meaning, not case or grammar |
| `_row_parser` referenced in `mock.patch("app.jobs._row_parser")` | string reference |
| a pre-existing helper the ticket only edited | not introduced by the ticket |
| test function names (`test_<sentence>`) | needs judgement; renaming can break discovery |
| enum values, database columns, JSON fields | machine values shared with other layers |

**Never automatic:** package names, exported symbols, file, module or directory renames, formatting and import order. Formatting and import order are tool-enforced, so they fail the required checks (Process step 5), not the Standards axis.

## 2. When the cycle runs

After both axes report (Process step 6), run the cycle only when all of these hold:

- the review is a ticket review (never a release or polish review, never triage);
- at least one Standards finding is naming-only;
- the automatic cycle has not run in this review. Every re-review and resumption inside the review counts as the same review;
- hardening has not started in this review;
- the required checks and baseline tests passed (Process step 5).

Other blocking findings do not prevent the cycle; they only skip the re-review (flow step 6).

Because the cycle always runs before hardening, the hardening gate runs once, on content that already includes the renames. Nothing is certified twice, and the hardener needs no new input.

## 3. Flow

1. **Delegate.** If `code2b-implement` is not available in this session, the cycle does not run: the naming findings stay ordinary blocking findings, and the report says the automatic fix was skipped because `code2b-implement` is unavailable. Never rename yourself. Otherwise invoke `code2b-implement` (Skill tool) with one **review-origin naming task** for all naming-only findings of the review: review ID, ticket ID, original ticket base, checkpoint SHA, finding IDs, the cited rule per finding (file + rule), and one row per rename (file, symbol kind, old name, new name). Scope: only these renames, only in the listed files.
2. **Implement.** `code2b-implement` renames, changes nothing else, runs the checks, appends one Low-risk item per finding to the ticket's handoff file, never commits, and returns to you. It stops and returns without editing on a collision, a string reference, a reference outside the listed files, or a visibility change; after editing, it stops on a failing check.
3. **Verify.**
   - `git status --porcelain` and `git diff --name-only`: the changed files are a subset of the listed files (the ignored handoff file does not count).
   - `git diff --word-diff`: every change is an `old → new` token change of a listed rename.
   - The required checks and the full ordinary test suite pass on the new content, under the rules of Process step 5.

   If `code2b-implement` stopped without changes, the cycle is used up: the naming findings stay ordinary blocking findings and the review is failed with its reason. If verification fails or `code2b-implement` stopped after editing, the cycle has failed as a whole: create no checkpoint, leave the changes uncommitted, report the review as **failed** with the reason, and ask `### **Discard the automatic rename changes in <files>?**`, where `<files>` is every file the task changed, the listed files and any file outside the list. Yes → restore exactly those files to the checkpoint (`git restore --source=<checkpoint-sha> --worktree -- <files>`). No → leave them. Either way the review stays failed and the naming findings stay blocking. Never discard without the developer's answer. Do not keep part of the result: never offer to discard only the out-of-scope files and keep the correct renames, never continue to re-review, never start hardening. Say "failed", not "paused". The same rule is inline in `SKILL.md` step 6a. The next developer-invoked review starts over.
4. **Checkpoint.** Create a new checkpoint commit under Process step 1 rules (only the renamed files; never a handoff file, `.code2b/` or a mutation history), message `<ticket-id>: <ticket-title>`. Record its SHA and tree. It is the recorded checkpoint for the rest of the review, like a checkpoint after a hardener repair. Never push it.
5. **Notify.** Tell the developer in one sentence per fix, for example: `Auto-fixed naming: renamed _row_parser to _parse_row in src/jobs/runner.py (functions are snake_case verb phrases, COMPANY_STANDARDS).` It is a notice, not a question; do not wait for an answer. Write it as its own message right after the checkpoint commit succeeds, in the same turn that launches the re-review sub-agents and before those tool calls: the text of that turn is the notice, not "Verified, creating the checkpoint" (that text comes before the commit and is not the notice). Never skip it, and the final report does not replace it. The final report lists the fixes again (step 8, see Report).
6. **Re-review.**
   - **Naming findings were the only blocking findings:** re-run both axes (Process step 6) on the complete ticket diff, from the original ticket base to the new checkpoint. Then continue normally: hardening (step 7) and aggregation (step 8).
   - **Other blocking findings remain:** do not re-review. The review is failed with the remaining findings. The next developer-invoked review covers the renames.
7. **A naming finding remains.** Any naming finding in the re-review, the same one or a new one, is an ordinary blocking finding: the review fails and lists it for the developer. There is no second automatic cycle.

## 4. Report

- **Step 8 output:** an "Automatic naming fixes" list: per fix, the finding ID, file, `old → new`, the cited rule and the checkpoint SHA that contains it; `None` when no cycle ran. A cycle that failed verification is listed with its reason and the developer's discard answer.
- **Failed review:** every remaining naming correction, including findings that were never eligible (exported symbols, package names), is listed as an exact `old → new` rename, so the developer can hand it to `code2b-implement` in one step.
- **Full success:** the change-log entry request at Approve names the naming items by their handoff indexes, like every other item, and "Problems encountered" names the automatic naming fixes, so `code2b-polish` can see recurring naming problems.
