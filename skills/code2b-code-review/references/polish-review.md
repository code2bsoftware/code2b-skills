# Polish review (`code2b-code-review polish`)

Announce: "Polish review — run `<run-id>`, hardening mode `diff-and-impact`." It reviews the complete change of one `code2b-polish` run. There is no Linear ticket; never invent one.

**Who starts it.** `code2b-polish` invokes it automatically after the lead's approved changes are applied, and again after each approved repair. The developer may invoke it to resume a run that has a handoff. This is the only case in which another skill starts a final review; ticket and release reviews stay developer-started, and no other skill may start any review type.

This file replaces Process steps 1 to 3, 9 and 10 of the ticket review. Steps 4 to 8 (standards sources, checks and baseline tests, both axes, hardening, aggregation) apply with the changes below.

## 1. Inputs

Read `.code2b/polish/<run-id>/handoff.md` and `plan.json` ([format](../../code2b-polish/references/run-state.md)): the polish base and branch, the pre-existing changes, the source evidence references, every approved requirement (`P<n>`, `R<n>`) with its exact approved text, approver and time, the changed files, the risk information, the verification results, the finalization plan and the earlier cycles.

No handoff, a handoff without approved requirements, or contradictory fields: stop and return the gap to `code2b-polish` (or tell the developer that the polish review starts from `code2b-polish`). Do not review the working tree on your own.

## 2. Read the documents, before and after

Read the root project instructions, standards, glossary and relevant ADRs (Process step 1.2). Where the run changes a rule, term or decision, read both versions: the file at the base (`git show <base>:<path>`) and the file in the snapshot. **A newly edited rule never justifies itself**: judge each change against its source evidence and against the rules, ADRs and COMPANY_STANDARDS it did not change.

## 3. Pin the snapshot without committing

The polish commit is made later, once, by `code2b-polish`. The review pins an immutable snapshot that changes no branch, HEAD, index or working tree:

1. HEAD is the polish base on the recorded branch. If HEAD moved, stop and return to `code2b-polish` to re-establish the scope.
2. The **polish paths** are the handoff's changed files, plus test files from approved hardening tasks. None of them may be a pre-existing change, ignored, under `.code2b/`, a handoff, a mutation history, a `docs/history/code-changes/` entry file or a `docs/retrospective/` file (the records are verified separately, step 6). Any other working-tree difference stays outside the snapshot.
3. Build the snapshot:
   ```bash
   GIT_INDEX_FILE=<tmp> git read-tree <base>
   GIT_INDEX_FILE=<tmp> git update-index --add --remove -- <polish paths>
   GIT_INDEX_FILE=<tmp> git write-tree          # tree T
   git commit-tree T -p <base> -m "polish <run-id> snapshot <cycle> (unreviewed)"   # commit S
   ```
   S is an unreferenced commit object: a pinned checkpoint that no branch points at. Record S and T in the handoff.
4. Review range: `git diff <base> <S>`. Confirm it is non-empty and touches exactly the polish paths. Every cycle reviews this complete diff from the original polish base, with the new paths since the previous cycle noted for information only.

## 4. Spec source

The approved requirements from the handoff, with their exact approved text. They replace the ticket on the Spec axis and are the hardener's criteria.

## 5. Checks (Process step 5, adapted)

Bind every result to T. When unrelated working-tree changes could influence a check, run it on a materialized copy of S (`git archive S | tar -x -C <run-owned temp dir>`) or ask the developer.

- **Application code, check implementations, configuration, CI or hooks in the diff:** the required checks from the standards plus the full ordinary test suite, as in a ticket review. New or changed checks run on the whole project and their findings are reported. **A failing required check, including a new check that fails on existing code, prevents a pass, also when follow-up tickets exist.**
- **Documents only** (`*.md` under `docs/`, ADRs, glossary, `CLAUDE.md`): verify that every path, ADR number, glossary term and command the changed text names exists, plus any documentation lint the project defines. Report the test suite as "not run: documentation-only change", never as passed.

Zero executed tests is never a test pass.

## 6. Both axes (Process step 6, adapted)

**Standards sub-agent**, in addition to its ticket-review brief:

- the standards sources at the base and in the snapshot, labelled as such;
- "(c) For changed documentation: contradictions with other rules, ADRs or the glossary; a rule that repeats an existing one; a rule whose only justification is itself; text that is not English or not in the project's documentation style. (d) ADR history: a settled decision rewritten instead of superseded, or a superseded ADR without its status. (e) Any change to `docs/COMPANY_STANDARDS.md` is a hard violation."

**Spec sub-agent**, with the approved requirements instead of a ticket, and this brief: "Report: (a) approved requirements that are missing or partial; (b) any change not covered by an approved requirement (scope creep, including unrelated application code); (c) applied text or configuration that differs from the approved text; (d) changes that do not address the source evidence they cite; (e) tests whose expectations contradict the approved requirements; (f) the finalization plan: an entry marked `finished` whose accepted work is not all applied, a partly declined entry not marked `half-done`, a removal of an entry with remaining work, a reason missing or not after `->`. Quote the requirement for each finding. Under 400 words."

## 7. Hardening

Always invoke `code2b-hardener` ([hardening-loop.md](hardening-loop.md)) with review type `polish`, review ID = the run ID, ticket `N/A`, mode `diff-and-impact`, the snapshot S and T, range `<base>..S`, and the approved requirements as criteria. It establishes applicability: `NOT-APPLICABLE` with evidence for documents or configuration without executable behavior, mutation testing for application code and check implementations. Approved test-only tasks go to `code2b-implement` as hardener-origin tasks with handoff `.code2b/polish/<run-id>/implement_handoff.md`; after verifying the repair, pin a new snapshot (step 3) and re-run both axes on the complete diff. The mutation-history record goes to `docs/history/diff_mutations/` through `code2b-report` (review type `polish`, ticket `N/A`, review ID = run ID).

## 8. Result

A polish review is a **full success** only when every approved requirement is present and nothing else is, both axes ran on the complete diff of the final snapshot, the required check evidence passed on T (or the documentation checks passed for a documents-only diff), hardening is `PASS` or `NOT-APPLICABLE` for T, no blocking finding remains, and the finalization plan matches the dispositions.

Present the result as in Process step 8, with the run ID, the polish base, snapshot S and T and the requirement list in place of the ticket fields. Then:

- **Full success:** `c2bviz review-passed record --polish <run-id> --head <S> --base <base>`, record the cycle in the handoff, and return to `code2b-polish`.
- **Failed or incomplete:** return every finding with its evidence to `code2b-polish`. Repair nothing: the lead approves each repair there, and the next cycle reviews the complete diff again. No automatic naming cycle (Process step 6a) runs in a polish review: naming findings are ordinary findings.

The review itself never commits, amends, pushes, prepares a PR body, asks for CodeRabbit, opens `code2b-visualize`, requests a code-changes entry, or says "Ready to merge". Its mutation-history record in `docs/history/diff_mutations/` (ticket `N/A`) stays uncommitted, also after the `lead-dev polished` commit: the next checkpoint of a ticket review stages it without a question, or an Approve commit carries it ([checkpoint-docs.md](checkpoint-docs.md#3-when-each-log-is-committed)).
