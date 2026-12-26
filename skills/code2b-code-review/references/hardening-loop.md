# Hardening gate and repair loop

The final-review coordinator (this skill, Mode B) owns this loop for both review types. `code2b-hardener` analyzes and proposes; `code2b-implement` performs approved test-only work; the coordinator decides sequence, verifies, and talks to the developer.

## 1. Gate

Invoke the hardener only when all of these hold for the current candidate:

- the required lint, build and typecheck checks pass, and the full ordinary test suite was discovered, executed and passed (Process step 5);
- the baseline is stable (no flaky test);
- Standards and Spec (step 6) left no unresolved correctness, security, standards or requirement finding, including test expectations that contradict the requirements.

Evaluate the gate after the automatic naming cycles of a ticket review (at most two) and the re-runs of the axes that follow them ([naming-fixes.md](naming-fixes.md)). Once hardening has started, no automatic naming cycle runs in this review: a naming finding from a later re-run of the axes is an ordinary blocking finding.

Otherwise hardening is `not started`. Report why; the review is failed or incomplete. Resolve known correctness problems before trying to improve a mutation score.

## 2. Invoke

Invoke `code2b-hardener` (SKILL.md, "Calls to other code2b skills") with the full hardening request (its "Entry check" table): review type (`ticket`, `release` or `polish`), review ID, ticket ID, release label or polish run ID (ticket `N/A` for release and polish), developer identity, mode (`diff-and-impact` for a ticket review, `full` for a release review), the candidate commit and tree, the review range, the criteria, the authorized scope, the resolved tool profiles, the budget (authorized minutes and minutes used), the existing run ID or parent run ID from `.code2b/hardener/runs/`, and the developer decisions so far.

Budget authorization starts at the mode default (`diff-and-impact`: 15 active minutes; `full`: 60). For a ticket the developer marks as important, you may propose up to 30 minutes; anything beyond needs explicit approval. Repairs never reset the budget.

## 3. Batch decisions

The hardener completes all independent safe work and returns one batch. Present it to the developer in one message: each finding with its mutants, location, requirement source, gap and proposed task or question; each open `timeout` or `error` mutant (or group with one cause) with its options; proposed scope expansions; profile or installation proposals; budget extension requests; candidate equivalents. Record every answer with the developer's identity and time and pass it back. Do not decide on the developer's behalf, and never treat silence or a general "go ahead" as approval of a specific exclusion.

## 4. Delegate an approved test task

For each approved test-only task, invoke `code2b-implement` (same call rules) with a **hardener-origin task**: review type and ID, ticket ID (ticket review), release run ID (release review) or polish run ID (polish review), the hardener run ID, task ID, finding and mutant IDs, the requirement source, the observed gap, the discriminating case, the approved test files and necessary test infrastructure, and the risk grade the developer approved (Stage 2 grades of `code2b-ticket-review`; `elevated` work is done together with the developer, `unknown` waits). `code2b-implement` returns to you when it ends; it never invokes this review and never commits. Its time is recorded but not counted against the hardening budget.

If it reports that the correct test exposes wrong application behavior, it leaves the failing test uncommitted and records the defect under **Outstanding** in its handoff entry. This red suite is not a failed check to loop on: do not run steps 5 and 6 for it, do not snapshot or checkpoint it, and do not repair or delegate again. Stop the affected hardening work and report the application defect to the developer (test, expected versus observed behavior, evidence), and that the failing test remains in the working tree: application repair is outside this loop and needs a separate implementation step and a new review.

## 5. Verify the repair

1. **Scope:** the changes since the last snapshot touch only the approved test files and test infrastructure (`git status --porcelain` and `git diff --name-only`). Paths under `docs/history/` and `docs/retrospective/` are project logs, not changes of the repair: they do not count here. Anything else stops the loop: report it and do not include it.
2. **Full suite on unmutated code:** run the full ordinary test suite (not only the new test, not a narrowed filter) and confirm discovery and a pass. If it cannot finish within the remaining authorization, report that and request more budget; never waive it silently. This run counts as post-repair checks in the hardening budget.
3. **New snapshot:**
   - ticket review: create a new checkpoint commit under Process step 1 and [checkpoint-docs.md](checkpoint-docs.md) (the verified repair and any pending log the rules stage, never `.code2b/` or handoff files), with its own imperative subject `<ticket-id>: Add tests for <behavior>` (never a repeat of an earlier subject), and record its SHA and tree;
   - release review: record a new candidate identity as described in [release-review.md](release-review.md#approved-test-changes).
   - polish review: pin a new unreferenced snapshot commit as described in [polish-review.md](polish-review.md#3-pin-the-snapshot-without-committing).
4. **Review the changed tests against the requirements:** re-run both axes (Process step 6) on the complete resulting diff, from the original ticket base (or the release baseline) to the new snapshot, noting which commits or files are new. The final Standards and Spec decisions must cover the complete diff, not only the added test.
5. **Resume the hardener** with the `Repair` field (changed test files, new snapshot identity, full-suite result). It revalidates selectively.

Then continue at step 3 until the hardener returns `PASS`, `NOT-APPLICABLE`, or a result the developer chooses to leave open.

## 6. Final gate

Before declaring full success, confirm that both axes and the hardening evidence apply to the same final content identity (the final checkpoint tree, or the final release candidate identity). The one exception is a ticket review's second naming cycle, after which only Standards runs again ([naming-fixes.md](naming-fixes.md#3-flow) step 8); hardening still runs after it, on the final content. Results produced on older content never certify newer content; changes after the last hardening result need revalidation. A commit that changes only files under `docs/history/` or `docs/retrospective/` is not new content: the project logs are records, not reviewed code. A hardener `PASS` never overrules a real correctness, security, standards or requirement finding.

## 7. Record

When the review returns its result, request the mutation-history record through `code2b-report`, then, in a ticket review, commit it in a log-only commit (see "Reporting" in SKILL.md). Release and polish reviews leave their record uncommitted. Each review conclusion is one record revision of the run; a later conclusion of the same run is a new revision linked to the earlier one.

## Cancellation

If the developer cancels, tell the hardener to cancel (it stops its owned work, keeps evidence and returns `INCOMPLETE`), request the history record, commit it as in section 7, and report the review as incomplete. Never delete user work or retained evidence.
