---
name: code2b-code-review
model: opus
effort: high
allowed-tools: Bash(printenv CLAUDE_EFFORT)
description: "Two modes. (A) FINAL REVIEW - user-invoked, never started on your own initiative or by another skill, with two exceptions: code2b-polish starts `code2b-code-review polish` automatically for its run, and a running review calls itself with `continue …` to restore its effort, which never starts a review. `code2b-code-review` runs a ticket review of the complete ticket diff: verified checks, the Standards axis, automatic naming fixes through code2b-implement before the Spec axis (asks only before renaming persisted names), then the Standards re-check and Spec, then mutation hardening via code2b-hardener. `code2b-code-review release` runs a release review against a pinned baseline and release criteria. `code2b-code-review polish` reviews a lead-approved polish run without a ticket: no commit, no PR body, no CodeRabbit, no merge gates. After the developer pushes, it asks PRBot for the PR, waits for CodeRabbit and hands its findings to code2b-ticket-review. After CodeRabbit clears the pushed head, the same coordinator runs the final human review through code2b-visualize. (B) MINOR-FINDING TRIAGE - the only mode another skill may invoke: code2b-ticket-review's PR findings mode passes CodeRabbit minor, trivial and info findings to judge validity and fix risk. Read-only: no commit, PR body, change-log or hardening; never starts the final review."
---

Adapted from Matt Pocock's `code-review` (v1.3.1). It keeps that skill's two separate review axes, its parallel reviewer isolation, and its full code-smell baseline. It adds a checkpoint commit before the review, a mutation-hardening gate coordinated with `code2b-hardener`, a release review type, a finalization step that runs only after full review success, and a separate read-only triage mode for CodeRabbit minor findings.

## Questions to the developer

Write every question, approval request or choice addressed to the developer as a bold level-3 Markdown heading on its own line, for example `### **Has CodeRabbit finished its review of this head, and with how many findings?**`; where headings do not render, use bold text alone. Keep the exact English wording and the order of the interaction. Never claim a larger font, and never use raw HTML or terminal escape sequences. Only developer-facing interaction is formatted this way: sub-agent briefs, log requests, commit messages and the PR body keep their normal formatting. (Shared contract item 9 in `code2b-setup-project`.)

## Model and effort

This skill runs on Opus at effort `high` (shared contract item 14 in `code2b-setup-project`). The frontmatter sets both for the turn that starts the skill. A later turn, also one that a finished background command starts, runs at the session's own level and model. At the start of every turn, before anything else, also when the turn only answers a question and needs no other tool call:

1. **Effort.** Run `printenv CLAUDE_EFFORT`. When it is not `high`, or prints nothing, correct it yourself, without a question: call the Skill tool with `code2b-code-review` and the argument `continue <ticket>` (ticket review), `continue release` or `continue polish <run ID>`. Then run `printenv CLAUDE_EFFORT` again. At most one correction per turn: when it is still not `high`, ask `### **Run /effort high. Is it set?**` and stop. After the answer, run the check again.
2. **Model.** The skill cannot correct it: when Claude calls a skill, the session keeps its model. When the model you run on is not an Opus model, ask `### **Run /model opus. Is it set?**` and stop. After the answer, check again and continue at the same step.

Do no other work while a check fails. No answer from the developer waives it.

- **`continue …` starts nothing from the beginning:** no checkpoint commit, no new review, no repeated write. It continues exactly the step this conversation is at: a waiting question of a subagent gets its answer through SendMessage, a `[code2b-visualize]` wake-up line goes to [references/final-human-review.md](references/final-human-review.md) section 3, and a yes to the new final review starts that review. Only when the conversation does not show the step, use "Where to continue" in [references/pr-and-coderabbit.md](references/pr-and-coderabbit.md#where-to-continue).
- **Still wrong after the correction or the developer's answer:** name the likely cause. The environment variable `CLAUDE_CODE_EFFORT_LEVEL` or an organization limit overrides both the skill and `/effort`; the developer unsets the variable and restarts the session.
- **Inside a subagent:** return the failed check to the caller, which asks the developer.
- Run exactly `printenv CLAUDE_EFFORT`, never `echo $CLAUDE_EFFORT`: the permission check refuses the variable expansion. Do not check or name an Opus version: the alias `opus` provides the newest one.
- Every sub-agent this skill spawns for an axis (Standards, Spec, and their re-runs) is an Agent tool call with `model: "opus"` and `effort: "high"`.
- Triage runs inside a sub-agent that `code2b-ticket-review` starts with the same model and effort.

**Calls to other code2b skills.** Every call to `code2b-implement`, `code2b-hardener`, `code2b-report`, `code2b-visualize` or `code2b-ticket-review` (PR findings mode only), here and in the references, follows shared contract item 15 in `code2b-setup-project`: a foreground Agent call (general-purpose, `model: "opus"`, `effort: "medium"`). Its prompt says "caller: `code2b-code-review` final-review coordinator", tells the subagent to load the skill with the Skill tool, and carries the complete request. Never load one of these skills with the Skill tool in this session: that lowers this review's own effort level. When the subagent ends with `QUESTION FOR THE DEVELOPER`, show the question word for word, wait, and return the exact answer to the same subagent with SendMessage. A final review of any type is started only by the main session: when you run as a subagent of a subagent, end with a `CALL REQUEST` instead.

## Choose the mode first

This skill has two purposes. Keep their rules apart.

| | A. Minor-finding triage | B. Final review |
| --- | --- | --- |
| Purpose | Before implementation: judge CodeRabbit minor, trivial and info findings and the risk of their proposed fixes | After implementation: review the implemented changes |
| Who may start it | `code2b-ticket-review` in PR findings mode, explicitly, with finding records | The user, explicitly; a yes to "Start the new final review of <ticket> now?" counts ([pr-and-coderabbit.md](references/pr-and-coderabbit.md#4-findings-handoff)). For the polish review type also `code2b-polish` (see below) |
| Writes | None | Checkpoint commits with the ticket's `docs/` changes and pending logs (ticket review), message finalization, mutation-history requests (through `code2b-report`) and the log-only commit of a ticket review's record (`logtool commit-logs`, never pushed); after a full-success ticket review, the PRBot request (through `code2b-report`), the watcher state and closed findings in the git-ignored `.code2b/review/`, and the marked block in the description of the ticket's open PR (step 9); after Approve, comment-log and change-log requests (through `code2b-report`) and the one commit and push of the new entry files in `docs/retrospective/human-review-comments/` and `docs/history/code-changes/` and the ticket's other pending logs; a polish review writes only its unreferenced snapshot commit object and the mutation-history request, whose record stays uncommitted; `code2b-hardener` and `code2b-visualize` keep their own ignored state |
| Section | "Mode A - Minor-finding triage" | "Mode B - Final review" (everything from "Setup dependency" on) |

- Run **triage** only when `code2b-ticket-review` (through the triage sub-agent it starts) invokes this skill in PR findings mode and passes finding records. Everything in "Mode B" (checkpoint, axes, `/pr`, change-log) does not apply to it.
- Run the **final review** only when the user explicitly invokes it. The fact that this skill can be invoked by another skill for triage is not permission to start a final review: if you were invoked by a skill or on your own initiative without finding records, do not run the final review; tell the user to invoke it.
- **A yes counts.** The developer's yes to `### **All CodeRabbit findings are closed. Start the new final review of <ticket> now?**` is their explicit invocation. Never start that review without it.
- **`continue …`** is a running review calling itself to restore its effort ("Model and effort"). It is accepted only while that review is in progress in this conversation, and it never starts a review.
- **The one other skill that may start one:** `code2b-polish` invokes `code2b-code-review polish` with its run ID after the lead's approved changes are applied. Only that skill, only that review type, only with an existing polish handoff. A polish request from any other skill, or a ticket or release review requested by `code2b-polish`, is refused.
- A triage result is never a review pass, and triage never starts the final review.

## Mode A - Minor-finding triage

Read-only assessment of CodeRabbit findings before any fix is implemented. Input from `code2b-ticket-review`: the PR, the linked Linear ticket, and one finding record per finding (stable finding ID/link, original CodeRabbit severity, the commit the finding refers to, description, proposed fix, file and symbol/hunk).

1. Check the setup as in "Setup dependency". Read the ticket and the applicable standards, glossary and ADRs.
2. Read the code at the current HEAD and, where needed, at the commit the finding refers to. Locate the code by file and symbol/hunk, not by line number alone.
3. For each finding decide:
   - is it **justified** (a real defect, standards violation or requirement gap), and is it **still current** in HEAD?
   - is it **already resolved**, a **duplicate** of another finding, or **not applicable** to this ticket?
   - what is the **impact of the proposed fix**, and does it fit the ticket's requirements and the applicable standards?
4. Grade the risk of the fix with the Stage 2 grades of `code2b-ticket-review` (a developer may also route a finding without a recognized severity here): `none`, `low`, `elevated` (demonstrated sensitive or high impact, e.g. database, schema, authentication/session, sensitive data, large deletions), or `unknown` (impact cannot be established). The CodeRabbit `Minor`, `Trivial` or `Info` label is not evidence of low risk. Grade the proposed fix as a whole, at the highest grade of its parts: a finding is one unit, never split into a `low` part to implement and an `elevated` part to hold. When a narrower fix would avoid the elevated part, name it in the reason as an option for the developer; it does not change the grade.
5. Return each record updated with: decision (`implement`, `rejected`, `duplicate`, `already-resolved`, `not-current`, `not-applicable`), risk grade of the fix (for `implement`), a short reason, the bounded fix scope for `low`/`none`, and any documentation issue or security problem found (the coordinator reports them; you do not). When a finding's decision depends on a documentation issue (a missing rule, or project documents that contradict each other, such as GLOSSARY against CODING_STANDARDS), do not settle it by choosing one document: name the issue for that finding, and the coordinator keeps the finding waiting.

A rejection always carries a short reason. Do not accept every comment blindly.

**Triage never:** edits files, stages or commits (no checkpoint commit), writes or finalizes a commit message, invokes `/pr` or prepares a success PR body, requests a change-log entry, invokes `code2b-report` or `code2b-hardener`, replies to or resolves CodeRabbit threads, or starts the final review or the automatic naming cycle. Return the results to `code2b-ticket-review`.

## Mode B - Final review

Two-axis review of a pinned diff, followed by mutation hardening of the same content:

- **Standards**: does the code conform to the applicable documented project/company rules and relevant architectural decisions, plus the code-smell baseline?
- **Spec**: does the code faithfully implement the requirements and acceptance criteria (the exact Linear ticket, or the release criteria), including whether the tests expect what the requirements say?
- **Hardening**: do the tests detect deliberate changes to the reviewed behavior? `code2b-hardener` measures it; this skill coordinates it.

Both axes run as **isolated sub-agents** so they don't pollute each other's context, then this skill aggregates their findings. A ticket review runs Standards first, fixes naming findings automatically, then runs the Standards re-check and Spec in parallel (step 6). Release and polish reviews run both axes in parallel.

### Review type and hardening mode

Choose from the invocation and announce both before anything else. Do not ask for a separate mode choice; the mode stays fixed for the whole review, including its repair cycles.

| Invocation | Review type | Hardener mode | Procedure |
| --- | --- | --- | --- |
| `code2b-code-review` (with or without a ticket reference) | Ticket review | `diff-and-impact` | the Process below |
| `code2b-code-review release` | Release review | `full` | [references/release-review.md](references/release-review.md), which replaces the ticket-specific steps |
| `code2b-code-review polish <run-id>` (from `code2b-polish`, or the developer resuming a run) | Polish review | `diff-and-impact` | [references/polish-review.md](references/polish-review.md), which replaces the ticket-specific steps |

The user invokes this mode manually after implementation, including after fixes for PR findings, or for a release candidate. Only the developer initiates a new ticket or release review; a polish review is started by `code2b-polish` as described above. Once initiated, this same review coordinator resumes its own review after developer-approved test-only repairs ([references/hardening-loop.md](references/hardening-loop.md)) and after its automatic naming cycles ([references/naming-fixes.md](references/naming-fixes.md)); that resumption is not a new review and gives no other skill permission to start one. The implementation skill (`code2b-implement`) neither reviews nor commits; it leaves the changes uncommitted. **The agent running `code2b-code-review` creates the checkpoint commit**, not the implementation agent and not a separate commit skill.

## Setup dependency

This review depends on the project documentation and files that `code2b-setup-project` sets up (the root CLAUDE.md "Code2b workflow" section, `docs/CODING_STANDARDS.md`, `docs/COMPANY_STANDARDS.md`, `docs/GLOSSARY.md`, `docs/adr/`). Before anything else, check that this setup exists. If it is missing or CLAUDE.md says mandatory setup is incomplete, stop and tell the user to run `code2b-setup-project` first. Do not substitute your own overview of the project for the missing setup.

## Fresh-session entry

Recommend that the user start a fresh session before invoking this skill. This skill cannot clear the conversation: do not claim that anything in it clears context or acts as a context-reset command.

The review runs in a clear context and does not expect a handoff from the implementation step. Reconstruct the context you need from the project instructions, documentation, the exact Linear ticket, and the repository state, rather than relying on the prior chat. A review should judge what is actually in the repository and the ticket, not what an earlier conversation believed was done.

In a ticket review, the one handoff input you do read is the ticket's handoff file `docs/<ticket-id>_implement_handoff.md` (for example `docs/cod-868_implement_handoff.md`), written by `code2b-implement`: its entries give the original ticket base, the finding records, and the indexed low-risk/high-risk items. Use it for the review scope, the finding identity and the change-log entry at Approve, never as evidence that the code is correct. If the file is missing, ask the developer; never guess a risk grade.

**Resume at the final human review.** Before step 1, run `c2bviz pending --ticket <id>` (`c2bviz` = `python3 -I <code2b-visualize skill dir>/scripts/c2bviz.py`) ([references/final-human-review.md](references/final-human-review.md)). Where `python3` does not start Python 3 (on Windows it is often missing or the Microsoft Store stub), use `python`, else `py -3`, in every `python3` command of this skill and its references (shared contract item 16 in `code2b-setup-project`). If a submission there is not `done`, continue at step 10 instead of starting a new review. When it is `done` and only log commits follow its head, answer `Ready to merge` and stop.

**Resume after a full success.** Continue the flow after the push instead of starting a new review when the working tree has no ticket changes and HEAD has a recorded full-success review. HEAD also counts when an ancestor has the record and every commit after it changes only `docs/history/` or `docs/retrospective/`: check HEAD, then its parents one by one, with `c2bviz review-passed show --ticket <id> --head <commit>`, and stop at the first commit that changes anything else (list a commit's files with `--no-renames`, so that a file moved out of the application code shows). Then continue at the step from "Where to continue" in [references/pr-and-coderabbit.md](references/pr-and-coderabbit.md#where-to-continue). Make no checkpoint commit and start no review.

## What counts as full success

Decide this up front, because everything after the review depends on it. A review is a **full success** only when all of these hold:

- The exact Linear ticket was resolved and its content was reviewed on the Spec axis (release review: the confirmed release criteria).
- Both axes ran on the pinned complete ticket diff (release review: the pinned release diff) of the final content. One exception: after a second automatic naming cycle only Standards runs again, and the Spec result on the content just before that cycle still applies ([references/naming-fixes.md](references/naming-fixes.md#3-flow) step 8).
- Required project verification, including discovered and executed baseline tests, has evidence and passed on the final content.
- No blocking findings remain unresolved, including confirmed CodeRabbit findings that are blocking (accepted as valid correctness, security, standards or requirement violations) but not yet fixed.
- The hardening outcome for the final content is `PASS` (plain, or visibly labeled with developer-approved deviations) or `NOT-APPLICABLE`, with evidence bound to the final content identity. `NEEDS-DECISION`, `INCOMPLETE` and `STOPPED` are never a full success. A hardening `PASS` never overrules a blocking review finding.

A **blocking finding** is an evidenced correctness, security, applicable-standards, or ticket-requirement violation that must be resolved before review can pass. For example: a ticket requirement is not met; a bug or security problem was found; an applicable standard was violated. (Failing required checks also prevent a pass, see above.) Code smells are never blocking findings and never restrict the developer. A concrete bug, security problem or standards violation found next to a smell is a blocking finding in its own right; the smell itself is not. Smells are always reported visibly as potential problems (see step 8). A blocking finding is not the same thing as blocking a Linear ticket in `code2b-ticket-review`.

Anything else is a **failed or incomplete** review. Missing ticket evidence, a skipped axis, missing verification evidence, failed required checks, unresolved blocking findings, or hardening that did not reach `PASS` / `NOT-APPLICABLE` can never be presented as a complete pass.

A failed or incomplete review leaves the checkpoint as an **unreviewed snapshot**. Do not finalize its message as successful, do not claim the ticket is completed, and do not create a success PR description. Fixes need another review of the resulting complete diff; a previous pass does not carry over to changed code or a changed review scope.

## Process

This is the ticket-review procedure. A release review follows [references/release-review.md](references/release-review.md) and a polish review follows [references/polish-review.md](references/polish-review.md) for steps 1 to 3 and the finalization, and these steps for the rest.

### 1. Resolve scope and create the checkpoint

1. **Resolve the exact Linear ticket.** State its identifier and title. Do not infer the ticket from a vague reference or unrelated history; if the reference is not exact, establish it before going further. **If the ticket cannot be fetched, ask the user to send the Linear ticket's content and stop.** Do not continue (no checkpoint, no review) until the user has provided clear ticket text.
2. **Read the project's rules.** Read the root project instructions and the applicable standards, glossary, and ADRs. Project CODING_STANDARDS takes precedence over COMPANY_STANDARDS, according to the agreed project workflow.
3. **Inspect the repository state.** Look at the current branch, staged and unstaged changes, and relevant untracked files. Establish precisely which changes belong to the ticket. If ownership or scope is ambiguous, ask the user. For `docs/`, also run `logtool pending --ticket <ticket-id>` ([references/checkpoint-docs.md](references/checkpoint-docs.md#1-inspect)).
4. **Record the baseline and the original ticket base.** Record the current HEAD as the pre-checkpoint baseline, and record the current branch. Run the whole workflow on the current branch, whatever its name (including `main`). Never create, switch to, or check out another branch. If earlier commits are also part of the ticket (an earlier checkpoint, a PR with earlier commits, a repeated fix cycle), establish the **original ticket base**: the commit the ticket's work started from (normally the merge-base with the PR's target branch, or the base recorded in the ticket's handoff file). Confirm it with the developer when it is not evident. Do not silently exclude earlier ticket commits: a new checkpoint must never narrow the review to the latest commit.
5. **Commit only verified ticket changes.** Stage and commit only the changes you verified as belonging to the ticket. Preserve unrelated work, untracked files, and the user's existing staging: nothing unrelated should be committed or destroyed. Never use an indiscriminate stage-all operation (such as `git add -A`, `git add .`, or `git commit -a`) that would sweep unrelated changes into the checkpoint. Under `docs/`, follow [references/checkpoint-docs.md](references/checkpoint-docs.md): stage the ticket's own document changes and the pending new log entry files whose entries name this ticket, `none` or `N/A`; ask one batched question for a document missing from the handoff, a rule document, another ticket's log entry or an edited or deleted entry file; never stage a `*_implement_handoff.md` file, an entry file in `docs/history/code-changes/` or `docs/retrospective/human-review-comments/` or `docs/COMPANY_STANDARDS.md`. Never stage anything under `.code2b/` (hardener, polish and visualize state). Do not include secrets.
6. **Use the checkpoint message** `<ticket-id>: <ticket-title>`. The subject is imperative: when the ticket title is not an imperative verb phrase, use `<ticket-id>: <imperative rewording of the title>` (`Currency prefix for prices` → `Add a currency prefix to prices`). When an earlier commit of the ticket range already has that subject (a repeated fix cycle), use an imperative subject that says what this checkpoint changes. No checkpoint reuses the subject of an earlier commit in the ticket range. Later checkpoints of the same review get their own subjects: a naming cycle ([references/naming-fixes.md](references/naming-fixes.md#3-flow) step 6) and a hardener repair ([references/hardening-loop.md](references/hardening-loop.md#5-verify-the-repair)).
7. **Record the resulting commit SHA.** This commit is an unreviewed snapshot. It is not evidence of review success, ticket completion, or merge readiness, so never present it as such.

**If the checkpoint commit fails** (for example a git error, a read-only repository, or a rejected hook), stop immediately. Report the exact error and ask the developer to create the checkpoint commit themselves: only the verified ticket changes, on the current branch. Tell the developer to write an explicit, clear commit message, because this workflow will not amend it later: first line `<ticket-id>: <ticket-title>` under the subject rule of item 6, then a concise summary of what the commit changes. Until a checkpoint commit exists, the workflow stays stopped: do not review the uncommitted working tree, do not pin the range to anything else, and do not run any later step. When the developer says the checkpoint exists, verify it before continuing: it is HEAD on the recorded branch, its parent is the recorded baseline (or the established review base), it contains exactly the verified ticket changes and the `docs/` files [references/checkpoint-docs.md](references/checkpoint-docs.md) allows, and its message follows the format. Record its SHA. A developer-created checkpoint was not created by this workflow, so step 9 keeps its message unchanged (see the amend conditions).

If there are no ticket changes to checkpoint, do not create an empty commit. Pending logs alone are not ticket changes: leave them pending. Instead, clarify with the user which existing commit or range should be reviewed.

**Never push the checkpoint commit**, and do not merge it. Pushing is explicitly forbidden in this workflow.

### 2. Pin the review range

Review the pinned complete ticket diff, including the checkpoint, against the original ticket base. The same range is the starting point of the hardener's `diff-and-impact` scope. Pin it to explicit commits (the original ticket base and the checkpoint SHA, or the existing commit/range clarified above), not to moving refs. In a repeated cycle, also note which commits are new since the previous review, for information only: both axes still review the complete ticket diff, because a previous pass does not carry over to changed code.

Capture the diff command once: `git diff <base>...<checkpoint-sha> -- . ':(exclude)docs/history/' ':(exclude)docs/retrospective/'`. The project logs are records, not ticket content, so no axis judges them. Also note the list of commits via `git log <base>..<checkpoint-sha> --oneline`.

Before delegating, confirm that both ends resolve (`git rev-parse`), the diff (without the logs) is non-empty, and the range has the intended content: the ticket changes you established in step 1. A bad ref, an empty diff, or the wrong content should fail here, not inside two parallel sub-agents.

### 3. Identify the spec source

The spec is the exact Linear ticket resolved in step 1: its requirements and acceptance criteria, either fetched from Linear or as the clear ticket text the user provided. Pass it to the Spec sub-agent and, as criteria, to the hardener.

### 4. Identify the standards sources

Search the repo for every file that documents how code should be written, including the root project instructions, the applicable standards, the glossary, and the relevant ADRs read in step 1. When `CODING_STANDARDS.md` or `CONTRIBUTING.md` exists, it must be on the list. Where project CODING_STANDARDS and COMPANY_STANDARDS conflict, project CODING_STANDARDS takes precedence. The "Project choices" section of CODING_STANDARDS is part of it: each answer replaces the company default it answers (a COMPANY_STANDARDS rule marked *Default (project choice Qn)*); `not used` means that stack's company sections do not apply; without an answer the company default applies. Company and project rules apply to new and changed code (COMPANY_STANDARDS scope rule): untouched existing code is not a finding, and a naming finding on a name the ticket did not touch goes to the non-blocking "Pre-existing naming" list (step 8).

On top of whatever the repo documents, the Standards axis always carries the **smell baseline** below: a fixed set of Fowler code smells (_Refactoring_, ch.3) that applies even when a repo documents nothing. Two rules bind it:

- **The repo overrides.** A documented repo standard always wins; where it endorses something the baseline would flag, suppress the smell.
- **Always a judgement call.** Each smell is a labelled heuristic ("possible Feature Envy"), never a hard violation. Smells are investigation signals, not automatic mandates to refactor. Like any standard here, skip anything tooling already enforces.

Each smell reads *what it is* → *how to fix*; match it against the diff:

- **Mysterious Name**: a function, variable, or type whose name doesn't reveal what it does or holds. → rename it; if no honest name comes, the design's murky.
- **Duplicated Code**: the same logic shape appears in more than one hunk or file in the change. → extract the shared shape, call it from both.
- **Feature Envy**: a method that reaches into another object's data more than its own. → move the method onto the data it envies.
- **Data Clumps**: the same few fields or params keep travelling together (a type wanting to be born). → bundle them into one type, pass that.
- **Primitive Obsession**: a primitive or string standing in for a domain concept that deserves its own type. → give the concept its own small type.
- **Repeated Switches**: the same `switch`/`if`-cascade on the same type recurs across the change. → replace with polymorphism, or one map both sites share.
- **Shotgun Surgery**: one logical change forces scattered edits across many files in the diff. → gather what changes together into one module.
- **Divergent Change**: one file or module is edited for several unrelated reasons. → split so each module changes for one reason.
- **Speculative Generality**: abstraction, parameters, or hooks added for needs the spec doesn't have. → delete it; inline back until a real need shows.
- **Message Chains**: long `a.b().c().d()` navigation the caller shouldn't depend on. → hide the walk behind one method on the first object.
- **Middle Man**: a class or function that mostly just delegates onward. → cut it, call the real target direct.
- **Refused Bequest**: a subclass or implementer that ignores or overrides most of what it inherits. → drop the inheritance, use composition.

### 5. Establish checks and baseline tests

Establish verification evidence for the candidate before the axes and before any hardening.

The required checks are the lint, build and typecheck checks (and any other checks) the standards define, **plus the project's full ordinary test suite in every case**: a standard that names only lint or typecheck never removes the tests. Resolve them in this order:

1. The Q3 answer in the "Project choices" section of `docs/CODING_STANDARDS.md`: its commands, working directory and source paths (for example `uv run mypy --strict api engine` from `backend/`). It replaces the company default commands; never run `mypy --strict src` or the default `grep` paths when the Q3 answer names others. `not used` means no company default commands apply.
2. Any other checks `docs/CODING_STANDARDS.md` defines.
3. Without a Q3 answer, the company default commands in `docs/COMPANY_STANDARDS.md` for the stacks the project uses (Q1).

If no document defines checks, the required checks are the project's typecheck and tests. Run them as needed to establish evidence.

- Tests must actually be discovered and executed: read the reported test count. Exit code 0 with no relevant tests is not a pass.
- Missing evidence, unavailable checks, or a failed required check cannot be represented as a complete pass; report them precisely.
- A failing or flaky test is explained, not repaired: the failing test, expected versus observed behavior, evidence, likely cause and proposed action. An environment-related failure is not proof that the test is wrong. Never weaken an assertion, skip a test, copy wrong application behavior into an expectation, or change application code to get green checks.

Bind every check result to the content it checked: the checkpoint SHA and its tree (with a clean working tree for the ticket files). A result obtained on another commit or on different working-tree content is not evidence for this snapshot; rerun the check.

Do not automatically repair code in this workflow, whatever the review or the checks find, with one exception: the automatic naming cycles of a ticket review (step 6a), at most two per review. Report every other needed correction for a separate implementation step, followed by another review. The only other repairs this review coordinates are developer-approved test-only tasks from hardening (step 7).

### 6. Spawn the sub-agents

Run every sub-agent in the foreground, with the model and effort from "Model and effort", and aggregate the reports they return. The sub-agents are isolated: they know only what you pass them, so pass the explicit scope, the source documents, and the ticket content.

**Order in a ticket review:** the Standards sub-agent runs alone first. Then the automatic naming cycle runs (step 6a). Then the Standards re-check and the Spec sub-agent run together, in parallel, on the complete ticket diff up to the latest checkpoint; when no cycle changed the code, Spec runs alone and the first Standards report stands. Before hardening, Spec runs once, on the renamed content. After a second naming cycle, only Standards runs again. A release or polish review issues both sub-agent calls together, in parallel, as before.

**Standards sub-agent prompt** should include:

- The full diff command and commit list.
- The list of standards-source files you found in step 4, the precedence of project CODING_STANDARDS (including its "Project choices" answers) over COMPANY_STANDARDS, the scope rule (new and changed code only), **plus the smell baseline from step 4** pasted in full (the sub-agent has no other access to it).
- The brief: "Report, per file/hunk where relevant, (a) every place the diff violates a documented standard or a relevant architectural decision: cite the standard (file + the rule); and (b) any baseline smell you spot: name it and quote the hunk. Distinguish hard violations from judgement calls: documented-standard breaches can be hard, but baseline smells are always judgement calls, and a documented repo standard overrides the baseline. For each violation of a documented naming rule, report the identifier, its kind, its declared visibility (local, private or exported), the file, the cited rule, one proposed new name, whether the ticket introduced it, changed its declaration or left it untouched (pre-existing), every reference location including strings, and whether it is a persisted name (DB, migration, JSON or wire field, HTTP path, env var, config key, enum value, log or metric key). For each violation of a Git rule on a commit, name the commit SHA. Skip anything tooling enforces. Under 400 words."

**Spec sub-agent prompt** should include:

- The diff command and commit list.
- The ticket identifier and title, and the fetched ticket content, including its requirements and acceptance criteria.
- The check and baseline-test results from step 5, labeled as results only: passing tests do not establish that their expectations are correct, and the implementation handoff is not correctness evidence.
- The brief: "Report: (a) requirements or acceptance criteria the ticket asked for that are missing or partial; (b) behaviour in the diff that wasn't asked for (scope creep); (c) requirements that look implemented but where the implementation looks wrong; (d) tests relevant to the diff whose expectations contradict the ticket, encode the implementation instead of the requirement, or leave a requirement unasserted. Quote the ticket line for each finding. Under 400 words."
- In a PR findings cycle, also the finding records from the ticket's handoff file marked as implemented (and those decided not to implement), with the brief: "For each finding marked implemented, state whether the diff actually addresses it; flag changes that implement a finding recorded as rejected or waiting."

Never spawn the Spec sub-agent with a guessed spec. Without ticket content, the workflow has already stopped in step 1.

### 6a. Automatic naming cycle

Ticket reviews only. After the first Standards report, classify each naming finding as described in [references/naming-fixes.md](references/naming-fixes.md#1-which-findings-are-fixed-automatically). The safety line is where a name lives: a name that exists only in this repository's code and that the ticket introduced, or whose declaration the ticket changed, is fixed automatically, also when it is exported, a test name or a file the ticket added. The coordinator picks the name when it needs judgement. Names that outlive the code (DB, migration, JSON or wire field, HTTP path, env var, config key, enum value, log or metric key) get one batched question, `### **Also rename these persisted names: <old → new, ...>?**`; a no keeps them blocking and the rest is still fixed. Pre-existing names the ticket did not touch go to a non-blocking "Pre-existing naming" list. An identifier the ticket names is never renamed.

When a finding is eligible, the required checks passed and hardening has not started, delegate the renames to `code2b-implement` as a review-origin naming task without asking the developer. The delegation is automatic: no choice, approval or explanation offer of `code2b-ticket-review` applies to it, and `code2b-implement` asks nothing; the only developer-facing step is the rename notice after the checkpoint. Verify the result, create a new checkpoint with its own subject (`<ticket-id>: Rename <old> to <new>`, or `<ticket-id>: Rename <n> identifiers to match naming rules`), and tell the developer with the rename table (the notice: a notice, not a question; send it right after the checkpoint commit and before the next sub-agents start; never skip it, format in [naming-fixes.md](references/naming-fixes.md#4-report)). Then run the Standards re-check and Spec in parallel on the complete ticket diff. At most two cycles per review: the second fixes only naming findings the re-check reports for the first time, and after it only Standards runs again. A naming finding that remains after that, or that a cycle skipped, is an ordinary blocking finding. Without `code2b-implement` in this session no cycle runs, the findings stay blocking, and Spec still runs.

**Failed cycle (verification fails, or `code2b-implement` stopped after editing): the whole cycle fails.** Create no checkpoint, leave the changes uncommitted, report the review as **failed** (not paused), and ask exactly `### **Discard the automatic rename changes in <files>?**`, where `<files>` is every path the task changed, the listed files, any file outside the list, and both paths of every move. Never offer to discard only the out-of-scope files and keep the other renames: no partial keep. Yes → restore exactly those paths to the checkpoint; No → leave them. The review stays failed either way and the naming findings stay blocking. Never continue to Spec or hardening. Never discard without the answer. Details: [references/naming-fixes.md](references/naming-fixes.md#3-flow) step 5.

### 7. Hardening

Run the hardening gate and loop in [references/hardening-loop.md](references/hardening-loop.md). In short: hardening starts only after the automatic naming cycles (step 6a, at most two), and only when the required checks and baseline tests pass and no known correctness, security, standards or requirement finding from step 6 is unresolved; then invoke `code2b-hardener` with the full hardening request; batch its decisions to the developer; delegate approved test-only tasks to `code2b-implement`; verify each repair, establish a new checkpoint with its own subject, re-run both axes in parallel on the complete resulting ticket diff, and resume the hardener. If the gate is not met, hardening is `not started` and the review is failed or incomplete with the reasons.

### 8. Aggregate

Present the two reports under `## Standards` and `## Spec` headings, verbatim or lightly cleaned. Do **not** merge or rerank findings, because the two axes are deliberately separate (see _Why two axes_).

End with a one-line summary: total findings per axis, and the worst issue _within each axis_ (if any). Don't pick a single winner across axes: that's the reranking the separation exists to prevent.

Then state, separately:

- The review type and hardening mode, the ticket identifier and title, the original ticket base, the checkpoint SHA and tree, and the reviewed range (and, in a repeated cycle, which commits are new since the previous review).
- The verification evidence: which required checks ran, the discovered and executed test count, their results, and anything missing.
- **Hardening**, as its own section: the hardener run ID and record revision, the content identity it certifies, the review diff versus the mutation scope, per-language tool and counts, the score presentation, the primary outcome with secondary causes and every developer-approved deviation, open decisions, and the budget used and remaining. `not started` with the reason when the gate was not met.
- **Automatic naming fixes**, as its own section: the rename table of each cycle (Finding · Kind · File · Old name · New name), headed by the checkpoint SHA that contains it and the cited rules, or `None`. Below it: skipped rows with their reasons, declined persisted names, and a cycle that failed verification with its reason and the developer's discard answer. Always include this section, also when the cycle succeeded ([references/naming-fixes.md](references/naming-fixes.md#4-report)).
- **Pre-existing naming (non-blocking)**, as its own list: each naming violation on a name whose declaration the ticket did not touch (file, name, cited rule, proposed new name), or `None`. These are not blocking and are never renamed automatically.
- **Git notes (non-blocking)**, as its own list: each Git-rule finding (for example a repeated or non-imperative subject) on a commit this review did not create or that is already pushed (`git branch -r --contains <sha>` is non-empty, or it is an ancestor of `@{upstream}`), or `None`. Never rewrite those commits: this workflow does not rewrite history, so such a finding is a note, never a blocking finding.
- **Code smells**, always as its own visible list: each smell found (name, file/hunk, one line on why it is suspicious), or `None`. When smells exist, state clearly that they are potential problems: they do not block the review or restrict the developer, but it is not safe to ignore them entirely.
- The outcome: full success, or failed/incomplete with the reasons (see _What counts as full success_). For a failed or incomplete review, list the corrections needed (a naming correction as one exact `old → new` rename, with a new name that does not collide) and say that the checkpoint remains an unreviewed snapshot and that a new review of the resulting complete diff is required after fixes.

### 9. Finalize only after full review success

Skip this step entirely unless the review is a full success. It applies to ticket reviews; a release review finalizes as described in [references/release-review.md](references/release-review.md).

**Verify the snapshot first.** Before finalizing, verify that HEAD, the branch, the index, and the working-tree ticket content still match the reviewed snapshot, and that the tree the hardener certified is the checkpoint's tree. New or changed code requires re-review. Never include unreviewed changes in a commit amendment. A message-only amendment keeps the tree, so the hardening evidence still applies to it.

**Amend the message.** Because pushing the checkpoint is forbidden in this workflow, no push check is needed. Amend the checkpoint commit message only if both of these hold:

- The checkpoint is still the current commit (HEAD is the recorded checkpoint SHA).
- It was created for this task by this workflow (it is the checkpoint SHA you recorded in step 1).

Final message format: keep the checkpoint's own first line (its subject from step 1, a naming cycle or a hardener repair; never replace it with `<ticket-id>: <ticket-title>`, which would repeat an earlier subject), then a concise, clear summary of everything that changed in this commit, without unnecessary detail. Earlier checkpoints are never reworded: no rebase.

Amend the message only. Preserve the reviewed tree and exclude any newly staged content (for example, `git commit --amend --only` amends the message without taking the index). Confirm afterwards that the commit's tree is unchanged from the reviewed tree.

If either condition does not hold, do not rewrite history. Keep the existing message, put the detailed context in the PR description instead, and disclose that the amendment was skipped.

Do not create an empty additional commit solely to improve the message.

**Record and commit the mutation history.** After the amendment (or after disclosing that it was skipped), request the mutation-history record and make its log-only commit ("Reporting"). The amendment must come first: it needs HEAD at the checkpoint.

**Prepare the PR body (mandatory).** After a full-success review you must always invoke Matt Pocock's existing `/pr` skill (Skill tool: `mattpocock-skills:pr`); the PR body it creates is required, so do not write the PR body yourself instead. Use it to prepare a concise PR body using its Summary, Evidence, and Merge Danger structure. Include the Linear ticket reference, the verified check results, and known limitations. Do not fabricate evidence. Do not imply that the `/pr` skill itself publishes a PR: it prepares the body only.

**Write the PR description.** After every full-success ticket review, the rounds after CodeRabbit findings included; never after a failed or incomplete review, a release review, a polish review or triage. Ask nothing. This is a GitHub write, not a Linear or Slack write, so you make it yourself, not through `code2b-report`.

1. Wrap the text in `<!-- code2b:pr-description:start -->` and `<!-- code2b:pr-description:end -->`, each on its own line, and save the block to `.code2b/review/<ticket-id>-pr-body.md` (git-ignored). The text itself contains neither marker.
2. Find the PR of the current branch: `gh pr view --json number,state,url,body`.
3. **Open PR:** build the new description in a temporary file outside the repository.
   - One marker pair in the PR's body: replace it, markers included, with the saved block. Every other character stays as it is.
   - No markers: the saved block first, then an empty line, then the existing text unchanged.
   - The body already holds the saved block: write nothing.

   Write it with `gh pr edit <number> --body-file <file>`, read it back with `gh pr view`, check that the block and the other text are as intended, and report the PR link.
4. **No open PR** (closed, merged, or `gh` says "no pull requests found", which is not a failure): write nothing to GitHub, create no PR and give no command that creates one. The saved block is written into the PR after PRBot opened it ([references/pr-and-coderabbit.md](references/pr-and-coderabbit.md), step 5).
5. **It cannot be written:** `gh` is missing or not signed in, a command fails, or the markers are damaged (only one of them, several pairs, or in the wrong order). Change nothing further, show the exact reason and the full text in chat. The review outcome does not change.

**Record the pass and continue with the push, the PR and CodeRabbit.** Last, record the pass for HEAD, which is the final checkpoint or the mutation-history log commit on top of it ("Reporting"): `c2bviz review-passed record --ticket <id> --base <original ticket base>`. Then follow [references/pr-and-coderabbit.md](references/pr-and-coderabbit.md) from its step 2: the developer pushes the checkpoint and the log commit together, the session notices the push by itself, asks PRBot for the PR when none is open, waits for CodeRabbit's check and processes the result. Zero findings → the final human review (step 10); findings → `code2b-ticket-review` PR findings mode, in a subagent. Do this after every full-success ticket review, the rounds after CodeRabbit findings included. Never claim that CodeRabbit has finished before its check or the developer says so.

### 10. Final human review after CodeRabbit clearance

Ticket reviews only. Follow [references/final-human-review.md](references/final-human-review.md): CodeRabbit's clearance of the pushed head is recorded ([references/pr-and-coderabbit.md](references/pr-and-coderabbit.md#3-coderabbit-result)), check that the open PR holds the current description, invoke `code2b-visualize` to build the review page, start its page server in this session, then process the Approve event (summaries with `i-have-adhd`, `code2b-report` writes them as entry files in `docs/retrospective/human-review-comments/` and writes the change-log entry file in `docs/history/code-changes/`, one commit and push of these entry files, or of the change entry alone when there are no comments, together with the ticket's other pending logs) and finish with the exact status `Ready to merge`.

## Not authorized by this workflow

Asking PRBot for the ticket's PR, once and through `code2b-report`, is authorized. Creating a PR in any other way, publishing, merging or closing a PR, changing its title, changing any text of its description outside the marked block of step 9, pushing (except the Approve log commit of step 10, made and pushed by `c2bviz event publish`), tagging, releasing or deploying, ticket closure, and automatic fixes (except the naming cycles in [references/naming-fixes.md](references/naming-fixes.md)) are not authorized by this workflow. Nor are creating Linear tickets, rewriting shared history, creating or switching branches, or replying to or resolving CodeRabbit threads. A successful release review is a review result, not permission to publish, push, tag, merge or deploy.

A local review pass is not a claim that an external reviewer such as CodeRabbit has passed the changes.

## Reporting

Delegate every log write and every Linear/Slack MCP write to `code2b-report`. Do not perform such writes directly. Invoke it as described in "Calls to other code2b skills"; call it unavailable only after that call fails, never from the skill list or assumption. The message that asks PRBot for the ticket's PR also goes through it (its action 13).

**Mutation history.** Whenever this review returns a result to the developer after `code2b-hardener` ran (success, failure, incomplete, stopped or cancelled), invoke `code2b-report` with the hardener's history payload to write one record, as a new entry file, to `docs/history/diff_mutations/` (ticket and polish review) or `docs/history/full_mutations/` (release review). A decision answered within the same live session is not a separate record. Mutation history is separate from the code-changes log and never replaces it. If delivery fails, the review outcome stays what it is, but the review handoff is incomplete: show the unresolved delivery and the exact Markdown and entry file path `code2b-report` prepared for manual writing, and never claim delivery. Retry only the report, never the mutations.

**Commit the record (ticket review).** After `code2b-report` confirms the record, and on full success after the step 9 amendment, commit it: `logtool commit-logs --ticket <id> --branch <recorded branch> --paths docs/history/diff_mutations/<new file> --message "<id>: Log mutation history (<run-id> record <NN>)"` (`logtool` = `python3 -I <code2b-report skill dir>/scripts/logtool.py`). This holds for every outcome: success, failure, incomplete, stopped or cancelled. It is a log-only commit: `git commit --only` of that one new entry file, so unrelated staged and unstaged work stays untouched. Never push it; it reaches the remote with the developer's push (step 9) or with the Approve push. A refusal or a failed commit never changes the review outcome: show the exact output, say the record is uncommitted, and that the next checkpoint or the Approve commit carries it. When the developer appended a failed delivery by hand, run the same command after they confirm the append. A release review leaves its `docs/history/full_mutations/` record uncommitted, and a polish review its `docs/history/diff_mutations/` record: neither has a commit step. Say so; the next checkpoint of a ticket review or an Approve commit carries them ([references/checkpoint-docs.md](references/checkpoint-docs.md#3-when-each-log-is-committed)).

**Change log after Approve.** The one `docs/history/code-changes/` entry of a ticket is requested only in step 10's Approve sequence (see [references/final-human-review.md](references/final-human-review.md)), never after the local final review. Supply `code2b-report` with all the information for the entry (who did the work, what changed, the ticket, the approve time, problems encountered (including every automatic naming fix), the code smells from this final review: a brief description of what was suspicious, or `None` when there were none or all were resolved, the **low-risk** and **high-risk** items, and the Docs paths) and invoke it to write the entry. `code2b-report` owns the entry format and file rules.

For the risk fields, name the ticket and the low-risk/high-risk **indexes** from the ticket's handoff file entries whose work is contained in the approved diff. `code2b-report` reads the descriptions from that file itself.

- Only executed tasks have indexes; rejected, duplicate, already-resolved, not-implemented, waiting or `unknown` findings are never included.
- If the file or an item's classification is missing, ask the developer; never invent it.

Do not write the log yourself, and do not request a log entry for a failed or incomplete review, nor from triage mode, nor for a hardener run by itself, nor a ticket-scoped entry for a ticketless release or polish review, nor after the local final review. Approve is the only trigger for the change log. The manual `code-changes` report through `code2b-report` is a fallback only for an approved head that has no entry.

**Review comments after Approve.** Step 10 supplies `code2b-report` with the summarized comments of an Approve event for `docs/retrospective/human-review-comments/`; `code2b-report` owns that format. The coordinator commits and pushes those entry files together with the code-changes entry and the ticket's other pending logs (`c2bviz event publish`).

Do not create completion history or publish automatic comments solely because a checkpoint exists. Apply the reporting/completion rules defined in the project's `docs/` folder and the root CLAUDE.md. Git commits are repository operations, not log-file reporting writes. A log-only commit is made by the skill that requested the log write, through `logtool commit-logs`; `code2b-report` never commits.

## Why two axes

A change can pass one axis and fail the other:

- Code that follows every standard but implements the wrong thing → **Standards pass, Spec fail.**
- Code that does exactly what the ticket asked but breaks the project's conventions → **Spec pass, Standards fail.**

Reporting them separately stops one axis from masking the other.
