# Release review (`code2b-code-review release`)

Announce: "Release review — hardening mode `full`." No single ticket is required, and none is invented or created.

This file replaces Process steps 1 to 3 and step 9 of the ticket review. Steps 4 to 8 (standards sources, checks and baseline tests, both axes, hardening, aggregation) apply as written, with the release diff in place of the ticket diff and the release criteria in place of the ticket.

## 1. Resolve the three inputs

Resolve all three explicitly before anything else. Ask for anything missing or ambiguous, and stop until it is resolved.

1. **Release baseline:** the previous release (tag or commit), or, for a first release, an initial baseline the developer explicitly confirms (for example the empty tree). It must be an ancestor of the candidate; otherwise ask.
2. **Release candidate:** a concrete snapshot: a commit (or tag resolved to a commit) plus, if the developer authorizes uncommitted content, that content's identity. Pin it as commit SHA and tree ID; never review a moving ref.
3. **Release criteria:** the release requirements and acceptance criteria, or a developer-confirmed ticket list whose requirements you then fetch (read-only). A bare ticket list whose contents cannot be obtained is insufficient: ask the developer for the contents. Never infer requirements from the implementation.

Also check setup (as in "Setup dependency") and the working tree state: the review works on pinned content; unrelated working-tree changes stay untouched.

## 2. Pin the review range

Review diff: `git diff <baseline> <candidate>`; commit list: `git log <baseline>..<candidate> --oneline`. Confirm both ends resolve and the diff has the intended content.

State both scopes separately in the output: the **release review diff** (what Standards and Spec judge) and the **full mutation scope** (all agreed application code, including eligible unchanged code and internal libraries, analyzed by the hardener in `full` mode).

No checkpoint commit and no commit-message amendment are made for a release review.

## 3. Spec source

The release criteria from input 3. Pass them to the Spec sub-agent (with the test-expectation scrutiny brief) and to the hardener as criteria.

No automatic naming cycle (Process step 6a) runs in a release review: naming findings are ordinary findings.

## Approved test changes

Approved hardener test tasks during a release review are implemented by `code2b-implement` as uncommitted changes; its handoff goes to `.code2b/hardener/runs/<run-id>/implement_handoff.md`, keyed by the release run ID. After verifying the repair (hardening loop step 5), record a **new candidate identity** without committing and without touching the developer's index: build the tree of the candidate commit plus the approved test files with a temporary index (`GIT_INDEX_FILE=<tmp> git read-tree <candidate>`, `GIT_INDEX_FILE=<tmp> git update-index --add <approved files>`, `GIT_INDEX_FILE=<tmp> git write-tree`). Revalidate the relevant evidence against that identity and re-run both axes on the release diff up to the new candidate. Tell the developer that the release candidate now includes uncommitted approved test changes that they need to commit through their normal process.

## Finalization and reporting

- Present the result as in Process step 8, with the baseline, the candidate identity, and the criteria source in place of the ticket fields.
- A full success is a review result only: not permission to publish, push, tag, merge or deploy.
- Request the mutation-history record for `docs/history/full_mutations/` through `code2b-report` (ticket `N/A`, release label when available, run ID, candidate identity). A release review makes no commit, so the record stays uncommitted: say so. The next checkpoint of a ticket review stages it without a question (its heading names `N/A`), or an Approve commit carries it ([checkpoint-docs.md](checkpoint-docs.md#3-when-each-log-is-committed)).
- No `/pr` body, no checkpoint finalization, and no ticket-scoped `docs/history/code-changes/` entry for the ticketless release. Per-ticket completion reporting stays with the ticket reviews of the actual ticket work.
- Ask for CodeRabbit's result only if the developer sends the release changes to CodeRabbit. The developer comes back when CodeRabbit has finished; then read its result through CodeRabbit MCP when it is usable (read-only), otherwise ask the developer. A release review starts no watcher and does not call PRBot.
