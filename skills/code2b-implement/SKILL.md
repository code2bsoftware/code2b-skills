---
name: code2b-implement
model: opus
effort: medium
allowed-tools: Bash(printenv CLAUDE_EFFORT)
description: "Implement an assessed Linear ticket, or approved fixes for CodeRabbit PR findings: execute the approved scope, use mattpocock-skills:tdd where applicable, run project checks, leave the changes uncommitted, and append an indexed handoff entry to the ticket's own handoff file in docs/ (named after the lowercase ticket ID, e.g. cod-868_implement_handoff.md), replacing another ticket's handoff file. Use when code2b-ticket-review automatically delegates the independent low/none tasks of a ticket (setup complete, not blocked, implementation-permitting standards verdicts) or, in PR findings mode, a finding fix that triage graded low or none; when the code2b-code-review coordinator delegates an approved hardener test-only task or, in a ticket review, a review-origin naming task (up to two per review: renames, file moves and listed string references only; delegated directly, never asks the developer); or when the user invokes it manually. Elevated/unknown tasks and findings (including every CodeRabbit major or critical finding) are never implemented autonomously, only together with the user. Never invokes code2b-code-review, never commits, and reports nothing (the handoff file is not a report)."
---

Implement the work described by the Linear ticket, within the scope assessed by `code2b-ticket-review`, or the approved fixes for CodeRabbit findings on an existing PR (PR findings input, below).

This is a separately maintained adaptation of Matt Pocock's `implement` skill. It keeps that skill's implementation, TDD, and checking responsibilities, but it does not review or commit. Review is a separate step the user starts explicitly by invoking `code2b-code-review`; the agent running that review creates the ticket-scoped checkpoint commit and owns everything after it. Keeping this skill free of review and commit actions is what lets the review start from the real uncommitted ticket changes.

## Model and effort

This skill runs on Opus at effort `medium` (shared contract item 14 in `code2b-setup-project`). At the start of every turn, before anything else:

1. Run `printenv CLAUDE_EFFORT`. When it is not `medium`, or prints nothing, ask `### **Run /effort medium. Is it set?**` and stop. After the answer, run the check again.
2. When the model you run on is not an Opus model, ask `### **Run /model opus. Is it set?**` and stop. After the answer, check again.

Do no other work while a check fails. No answer from the developer waives it.

- **Still wrong after the developer set it:** name the likely cause. The environment variable `CLAUDE_CODE_EFFORT_LEVEL` overrides both the skill and `/effort`; the developer unsets it and restarts the session.
- **Inside a subagent:** return the failed check to the caller, which asks the developer.
- Run exactly `printenv CLAUDE_EFFORT`, never `echo $CLAUDE_EFFORT`: the permission check refuses the variable expansion. Do not check or name an Opus version: the alias `opus` provides the newest one.

## Questions to the developer

Write every question, approval request or choice addressed to the developer as a bold level-3 Markdown heading on its own line, for example `### **Delete docs/demo-199_implement_handoff.md?**`; where headings do not render, use bold text alone. Keep the exact English wording and the order of the interaction. Never claim a larger font, and never use raw HTML or terminal escape sequences. Only developer-facing interaction is formatted this way: code, code comments and the handoff file keep their normal formatting. (Shared contract item 9 in `code2b-setup-project`.)

## Where this skill sits in the workflow

1. `code2b-ticket-review` assesses the ticket.
2. If setup is complete, the ticket is not blocked, and the applicable standards gate permits implementation, it shows a short table of what is implemented and automatically hands the ticket's independent `low`/`none` tasks to this skill, without asking. The ticket's `elevated` tasks, and the tasks that wait for them, stay with the developer. The developer may ask `code2b-ticket-review` for a detailed, read-only explanation of the scope; that never stops or changes this run. The user may also invoke this skill manually.
3. This skill executes the assessed scope, using `mattpocock-skills:tdd` where applicable and running project checks.
4. It leaves changes uncommitted and returns an implementation handoff. It invokes neither `code2b-code-review` nor a commit action.
5. While `elevated` or waiting tasks remain, the user continues them together with this skill (`code2b-implement <ticket>`). When all tasks are done, the user explicitly invokes `code2b-code-review`.
6. The agent running the manually invoked `code2b-code-review` workflow first creates a ticket-scoped checkpoint commit, then reviews the pinned diff and runs mutation hardening. Only full review success permits finalizing the checkpoint message under the agreed safeguards and invoking `/pr` to prepare the PR body. A checkpoint is not review success.
7. During that review, the coordinator may delegate a developer-approved, hardener-origin test-only task to this skill (see "Hardener-origin test task"). This skill performs it and returns to that same coordinator, which verifies it and resumes its review.
8. During a ticket review, the coordinator may also delegate up to two review-origin naming tasks: renames for naming findings it classified as eligible, without asking the developer (see "Review-origin naming task"). This skill performs it and returns to that same coordinator, which verifies it and resumes its review.

## Eligibility: autonomous vs. collaborative implementation

Autonomous implementation is authorized only for the independent `low`/`none` tasks of a ticket that is not blocked, whatever the rest of the ticket contains, in PR findings input for individual finding fixes as described below, and for a review-origin naming task (graded `none`).

A blocked ticket is not implemented at all.

- **Independent** means: the task uses nothing an `elevated` task creates or changes, and edits none of the same code. When that cannot be shown from the code, the task waits.
- **Out of scope stays untouched.** Never edit code for a task the request names as out of scope.
- **A dependency found during the work:** when a `low`/`none` task turns out to depend on an `elevated` one, stop that task, undo only your own edits for it, keep the others, and return it as waiting with the reason.
- **`elevated` and waiting tasks:** implement them only in collaboration with the user, who guides and approves the work as you go. Never start them on your own: tell the user which tasks they are and why.
- **`unknown` tasks** block the ticket: they wait for clarification and a new assessment.
- **`fallback` verdict:** accept it when the request marks it as permitted by a verified lead, and follow the existing code pattern the assessment names. Any other unresolved `fallback` blocks the ticket.
- **Manual run on a mixed ticket with an assessment:** implement the independent `low`/`none` tasks that are not done yet, then ask the user to work on the `elevated` and waiting tasks together, one at a time.

## PR findings input

`code2b-ticket-review` (PR findings mode) or the user may pass fixes for CodeRabbit findings on an existing PR. Each fix arrives with its finding record: PR and linked Linear ticket, stable finding ID/link, original CodeRabbit severity, the commit the finding refers to, description and file/symbol, our risk classification and its origin, the decision, and the bounded fix scope. Also expect the original ticket base.

- **Autonomous:** only a fix whose finding was triaged by `code2b-code-review` as `low` or `none` with decision `implement`. No additional approval step is needed for it.
- **Only together with the user:** every `elevated` fix, including every CodeRabbit critical or major finding (origin `coderabbit-critical` / `coderabbit-major`), and any finding without a recognized severity, unless the developer routed it through triage and it came back `low`/`none`.
- **Not implemented:** `unknown` findings until the developer clarifies them, and findings decided `rejected`, `duplicate`, `already-resolved`, `not-current` or `not-applicable`.
- Independent, clearly safe `low`/`none` fixes may proceed while other findings wait; a part of a waiting or `elevated` finding is not an independent fix. A fix that depends on a waiting finding or touches the same code waits too.
- A number of `elevated` or `unknown` findings does not block the ticket in this input mode; the affected findings wait locally.
- Work on the current branch (the PR's head branch). Never switch branches, push, or reply to or resolve CodeRabbit threads.
- Keep each fix within its bounded scope. If it turns out larger than triaged, or reveals new sensitive impact or a security problem, stop that fix and return it for reassessment; do not continue under a stale grade.
- Every fix still gets the relevant project checks here and the final review (`code2b-code-review`, invoked by the user) of the complete ticket diff afterwards.

## Hardener-origin test task

The `code2b-code-review` final-review coordinator (ticket, release or polish review) may delegate a test task that `code2b-hardener` proposed and the developer approved. Expect: review type and ID, the ticket ID (ticket review), the release run ID (release review) or the polish run ID (polish review), the hardener run ID and task ID, finding and mutant IDs, the requirement source, the observed gap, the discriminating case, the approved test files and necessary test infrastructure, and the approved risk grade.

- **Scope:** only the approved tests and the test infrastructure they need. Adding a test and modifying an existing one are both covered only when approved. Never change application code, never weaken an assertion, skip a test, or copy application behavior into an expectation that the requirement does not state.
- **Grades:** `low`/`none` tasks proceed; `elevated` tasks only together with the developer; `unknown` tasks wait.
- **TDD:** call the Skill tool with `mattpocock-skills:tdd` where applicable. The new or changed test must pass on the unmutated code; its failing ("red") evidence is the target mutant, which the hardener executes in an isolated copy. Do not edit application code to produce a red run.
- **Checks:** run the new test and then the full applicable test suite on the unmutated code, and report the discovered test count and results.
- **Stop and return** when the requirement is unclear, when the correct test fails because the application is wrong, or when the work needs anything outside the approved files.
- **Test may expose an application defect:** still write the approved test exactly as the requirement states, then run it and the full suite. Its failing run on the unmutated code is the evidence; do not prove the defect any other way (no ad-hoc script instead of the test). Do not change application code, weaken or skip the test, or edit it to pass. Leave the failing test uncommitted in the working tree, stop, and append the normal handoff entry anyway (a stopped task is still an entry): **Changed files** lists the test, **Checks** the failing test and the full-suite result, **Not implemented** the task as stopped for an application defect, and **Outstanding** the defect (test, expected versus observed behavior, evidence). Application repair is outside this task.
- **No review, no commit:** return the handoff to the delegating coordinator. Never invoke `code2b-code-review` (it is already running and resumes itself), and never commit; the coordinator owns checkpoints and snapshots.
- **Handoff file:** ticket review → the ticket's `docs/<ticket-id>_implement_handoff.md` with its normal indexes; release review → `.code2b/hardener/runs/<run-id>/implement_handoff.md` (first line `# <run-id>`), polish review → `.code2b/polish/<polish-run-id>/implement_handoff.md` (first line `# <polish-run-id>`); never an invented ticket and never another ticket's indexes. Skip the other-ticket cleanup for this task: delete no handoff file.

## Review-origin naming task

The `code2b-code-review` coordinator of a ticket review may delegate up to two naming tasks per review, one per automatic naming cycle ([naming-fixes.md](../code2b-code-review/references/naming-fixes.md)). It needs no developer approval: each rename is graded `none`, and it is the same automatic low/none path as a handoff from `code2b-ticket-review`. Never ask the developer anything about it: start at once, and do not wait for a choice, a confirmation or an explanation request. The coordinator decided which renames are eligible, picked every new name, and tells the developer what was renamed. Expect: review ID, ticket ID, original ticket base, checkpoint SHA, the cycle (1 or 2), and one row per rename: finding ID and cited rule, kind, file, old name, new name, the reference files, the string references to change (each with its file), and the file move, if any (`old path → new path`).

- **Scope:** only the listed rows: the declaration, every listed reference, the listed string references, the old name in comments of those files, and the listed file moves (`git mv`, then update the imports that name the path). Change nothing else: no behavior, formatting, import order, other names, other strings or test expectations. Use the language's rename tooling where available (for example `gopls rename`); otherwise edit the identifier tokens by hand.
- **Skip a row before editing** when its rename would collide with a name already declared in the same or an enclosing scope (or its move with an existing path), when the old name appears in a file or a string that the row does not list (`git grep -w <old>` and `git grep <old>`), or when the rename would change visibility (export, privacy prefix). Name the condition and where you found it. Perform the other rows: one bad row does not cancel the others. Never pick another name yourself.
- **Every row skipped:** change nothing, append nothing, and return with the reasons.
- **Checks:** run the required lint, build and typecheck checks (resolved as in `code2b-code-review` step 5: the Q3 "Project choices" answer first) and the full applicable test suite on the result, and report the discovered test count and results. If a check fails, stop and return with the result; do not repair further. The coordinator decides.
- **No TDD:** a rename changes no behavior; the checks are its verification.
- **No review, no commit:** return the handoff to the delegating coordinator, with the performed rows and the skipped rows and their reasons. Never invoke `code2b-code-review` (it is already running and resumes itself) or `code2b-report`, and never commit; the coordinator owns checkpoints.
- **Handoff file:** append one entry to the ticket's `docs/<ticket-id>_implement_handoff.md` with its normal indexes: **one** Low-risk item for the task (for example `Renamed 3 identifiers to match the naming rules.`), with one nested `review:` line per performed rename or move. Skipped rows go under **Not implemented** (`<finding> - skipped - <reason>`). Skip the other-ticket cleanup for this task: delete no handoff file.

## Inputs

When delegated by `code2b-ticket-review` (in a subagent, shared contract item 15 in `code2b-setup-project`; the caller named in the prompt is your caller), expect:

- The exact ticket reference.
- The assessed requirements.
- Per-task grades.
- Standards verdicts.
- Relevant evidence.
- The allowed scope, and the `elevated` and waiting tasks that are explicitly out of scope.

When the user invokes this skill manually, these are the same inputs to establish before starting; if there is no assessment for the ticket, ask the user rather than assuming grades.

## Execution

- Fetch the ticket from Linear and state its title before starting. If the reference is ambiguous, ask.
- Verify that the ticket and scope still match the assessment. Material changes require reassessment rather than assuming the earlier grades remain valid.
- Read and follow the applicable project documentation and setup requirements. Do not bypass ticket blocks or expand the approved scope.
- Call the Skill tool with `mattpocock-skills:tdd` where possible, at the agreed behavioral seams. Mechanical changes need appropriate verification instead; do not invent behavioral changes just to justify TDD.
- Run relevant typechecking and focused tests regularly, and the full applicable test suite at the end. Use the verification commands and paths of the Q3 answer in the "Project choices" section of `docs/CODING_STANDARDS.md` when the project records one, never the company default commands it replaces. Report unavailable or failed checks accurately.
- If new uncertainty, sensitive impact, or a security problem invalidates a task's low/none eligibility, stop the affected work and return the finding for reassessment. Do not repair unrelated code, and do not continue under stale grades.
- Write every code comment as described in "Code comments".

## Code comments

Every code comment and docstring you write or change is styled with the `i-have-adhd` skill. Target: a developer reading the code understands it from the comment, in as few words as that takes.

1. Before your first code edit, load the `i-have-adhd` rules: read its installed `SKILL.md` in full (read `third_party_skills/skills/i-have-adhd/SKILL.md` in the folder that holds this skill's base directory; it never appears in your skill list, and if that read fails it is missing), unless the developer already ran `/i-have-adhd:i-have-adhd` in this session. It is user-invoked, so the Skill tool cannot load it.
2. Apply its rules to a comment instead of a chat reply:
   - Lead with the point: the reason, constraint or non-obvious behavior the code itself does not show.
   - One short line by default. Use a short numbered list only for a multi-step procedure the code runs.
   - Concrete names and values (`max 100 items per page`), literal wording, no filler or idioms.
   - Self-explanatory code gets no comment.
3. Comment rules in `docs/CODING_STANDARDS.md` (language, docstring format, required headers) take precedence.
4. Existing comments stay as they are unless your change makes them wrong; then update them in this style.

If `i-have-adhd` cannot be found, still write comments by point 2 and name the gap under **Outstanding** in the handoff entry.

## Reporting

This skill reports nothing: no log entries, no Linear comments, no Slack messages, and it does not invoke `code2b-report`. Its own handoff file `docs/<ticket-id>_implement_handoff.md` (below) is workflow state for the final review, not a report or log, so it writes that file itself. The ticket's `docs/history/code-changes/` entry is written by `code2b-code-review` (through `code2b-report`) after Approve in the final human review, not after a successful local review; the developer can report `code-changes` manually through `code2b-report` only as a fallback for an approved head without an entry.

## Completion and review boundary

When implementation ends, leave the changes uncommitted and return a handoff containing:

- The ticket reference.
- Changed files.
- A summary of the implemented requirements.
- Checks run and their outcomes.
- Outstanding issues.
- The exact uncommitted diff scope for manual review.
- The `elevated` and waiting tasks that remain, each with its reason.
- The handoff entry you appended to `docs/<ticket-id>_implement_handoff.md` (or why it could not be written), and any other ticket's handoff file you deleted or kept.

**Next step.** While `elevated` or waiting tasks of the ticket remain, the next step is those tasks, together with the user through `code2b-implement <ticket>`, not `code2b-code-review`. When none remain, tell the user that the next step is to invoke `code2b-code-review` (final review), which reads the handoff file and reviews the complete ticket diff from the original ticket base. For a hardener-origin test task or a review-origin naming task, return the handoff to the delegating review coordinator instead; it continues its own review.

**Last CodeRabbit finding.** When a `code2b-code-review` coordinator waits in this session for the fixes, and the fix you just made together with the user closes the last open CodeRabbit finding, return to that coordinator: it asks the user about the new final review. Do not tell the user to invoke `code2b-code-review` then. This skill never starts a review.

## Handoff file `docs/<ticket-id>_implement_handoff.md`

Each ticket has its own handoff file, named after its Linear ticket ID in lowercase (a ticketless release review's test tasks use `.code2b/hardener/runs/<run-id>/implement_handoff.md` instead and a polish review's use `.code2b/polish/<polish-run-id>/implement_handoff.md`, each with the same entry format, the run ID in place of the ticket, and its own index sequence), for example `docs/cod-868_implement_handoff.md` for COD-868. Its first line is the ticket ID as a heading (`# COD-868`). When any implementation work ends (autonomous or collaborative, initial ticket or PR finding fixes, finished or stopped early with some work done), append one entry to the current ticket's file yourself, creating the file if needed. Do this before returning the handoff in the conversation. `code2b-code-review` and `code2b-report` read this file; nobody needs to copy the handoff by hand.

**Cleanup when you start a ticket.** Not for a hardener-origin test task or a review-origin naming task. Before any work, look for handoff files of other tickets (`docs/*_implement_handoff.md` whose name does not match the current ticket). For each one, check whether all its low-risk/high-risk items already appear in that ticket's entries in `docs/history/code-changes/` (same index or same description):

- all logged → delete the file automatically;
- some not logged (a ticket is logged in `docs/history/code-changes/` only after Approve in its final human review, and the handoff file stays the source until then; for example, its final human review has not been approved yet) → show the developer the unlogged items and ask whether to delete the file. Delete it only if the developer agrees; otherwise keep it and continue.

This cleanup is workflow-state maintenance, not a log write, and does not go through `code2b-report`. Never delete or rewrite the current ticket's file.

**File rules.**

- Handoff files are local workflow state and must be git-ignored. Check with `git check-ignore <file>`. If it is not ignored, still write it, never stage or commit it, and tell the developer that `code2b-setup-project` must add the ignore rule (`docs/*_implement_handoff.md`).
- Append-only while the ticket is current: never rewrite, reorder or delete its existing entries.
- Unique data: record each executed task once. Before appending, read the file's existing entries.

**Entry format.** Fields as Markdown list items, entries separated by a `---` line (with an empty line before and after it):

```markdown
# <TICKET-ID>            (first line of the file only)

- **Ticket:** <ticket-id>: <ticket title>
- **Date:** <MM-DD-YYYY HH:MM>
- **PR:** <PR reference, or none>
- **Branch:** <current branch>
- **Original ticket base:** <commit SHA or ref the ticket's work started from>
- **Executor:** <AI / human / both>
- **Changed files:** <every path you changed, including documents under docs/>
- **Checks:** <command - result, and the HEAD SHA plus "uncommitted changes" they ran on>
- **Low-risk:**
  - {1: Added validation for an empty search query.}
- **High-risk:**
  - {1: Changed database pointer ownership to prevent concurrent access errors (coderabbit-major).}
    - finding: <finding ID> · <original CodeRabbit severity> · <link> · commit <SHA> · <file (symbol)>
    - reference: src/db/pool.py::Pool.acquire (modified); src/db/legacy_lock.py::global_lock (deleted)
- **Reworked:** <category and index of an already recorded task reworked in this session, or None>
- **Not implemented:** <finding or task - status - short reason, or None>
- **Outstanding:** <open issues, or None>
```

- **Low-risk**: one very short sentence per executed `low`/`none` task (about 12 words or fewer, no parentheses, no test details; those belong under **Checks**). **High-risk**: a short description per executed `elevated` task (a little more detail is allowed, no bloat), ending with exactly one origin tag: `(coderabbit-critical)` or `(coderabbit-major)` for a CodeRabbit critical/major finding, `(elevated)` for work our assessment or triage graded elevated. An empty category is `None` on the field line.
- **Reference** (High-risk items only): a nested `reference:` line that locates the code the item changed, so the final human review (`code2b-visualize`) can show it. Format: one or more targets separated by `; `, each `<path>::<symbol> (<change>)`:
  - `<path>`: repository-relative file path; for `deleted`, the path at the original ticket base.
  - `<symbol>`: the changed function, method, class, constant or type (`Cart.total` for a method); `*` for a whole file without symbols (configuration, migration, data).
  - `<change>`: `added`, `modified` or `deleted`. Deleted code stays locatable on the old side of the diff.
  - Name every file and symbol the item changed, from the code you actually edited; never line numbers. Write it when the item is recorded. When rework moves the change, add the new line under **Reworked** as `High-risk {<index>}` with a nested `reference:` line. Never put tracking markers or special comments into application code. If you cannot name the location, write the item without the line and say so under **Outstanding**: the final human review then locates it with the developer.
- A PR finding fix carries its finding record as a nested `finding:` line under its item. A hardener-origin test task carries a nested `hardener:` line: `hardener: <run-id> · task <task-id> · findings <ids> · mutants <ids>`. A review-origin naming task's one Low-risk item carries one nested `review:` line per rename or file move: `review: <review-id> · findings <ids> · <old> → <new>` (paths for a move). Not-implemented findings (`unknown`, waiting, rejected, duplicate, already-resolved, not-current, not-applicable) go only under **Not implemented**; they never get an index. The `elevated` and waiting tasks of a ticket that are not done yet go there too, one per line, as `<task> - waiting - <reason>`.
- **Indexes.** Low-risk and High-risk each have their own sequence per ticket. A new ticket starts at `1` in each category; every new task gets the next number after the highest index already recorded for that ticket and category, across all entries and cycles. If the ticket's handoff file was deleted earlier and is now created again (for example for later PR findings), continue after the highest index already logged for that ticket in `docs/history/code-changes/`, so a new item never reuses a logged index.
- **Uniqueness.** The index identifies an item and takes precedence, but always read the descriptions too: a task whose description already appears for the ticket (under any index) is already recorded; do not add it again. Rework of a recorded task (for example after a failed review) keeps its index: name it under **Reworked** instead of adding a new item. If an existing index carries a materially different description than the task you are recording, do not overwrite it; tell the developer about the conflict.

Passing tests are not a code review; do not claim that they constitute a successful review.

Do not invoke `code2b-code-review` and do not commit, including when all checks pass. Do not mark the ticket reviewed or close it. The downstream review/completion workflow owns those later decisions, and checkpoint creation belongs to the agent running `code2b-code-review`, never to this skill.
