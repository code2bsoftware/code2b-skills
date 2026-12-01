# Outcomes, categories and score

Mutant categories describe individual mutants. Overall outcomes describe a run. They are different vocabularies; never report a mutant category as a run status.

## Mutant categories

Each mutant has exactly one category (manifest field `status`):

| Status | Meaning | In score |
| --- | --- | --- |
| `killed` | A test failed because of the mutation (assertion, or a valid mutation-caused runtime failure). | killed |
| `survived` | The valid mutant ran and no required test failed. | not killed |
| `timeout` | Exceeded its own per-mutant timeout. Never counted as killed; open until the developer decides (rerun with an approved longer timeout, accept an exclusion, or investigate). | not killed |
| `invalid` | Could not compile or load. Not killed by tests. | excluded, shown separately |
| `error` | Execution or infrastructure error (runner crash, unavailable service, connection error, no tests ran). Never a kill; open until resolved. | excluded, shown separately |
| `candidate-equivalent` | Survivor argued to be equivalent, pending a developer decision. | not killed |
| `excluded-equivalent` | Developer-approved equivalence exclusion. | excluded from adjusted score |
| `excluded-accepted-risk` | Developer-approved non-equivalent exclusion (accepted risk). | excluded from adjusted score |
| `not-executed` | Not run; `reason` is `budget`, `cancelled`, `interrupted`, `tool-unsupported`, `service-unavailable`, `approved-reduction` or another recorded reason. | excluded, shown separately |

Scope-level gaps are recorded separately from mutants: `uncovered` (no ordinary test executes it), `unsupported` (region or operator the tool cannot mutate), `excluded` (approved scope exclusion), `unprocessed` (agreed scope not yet processed). Never imply that any of these were tested.

A surviving mutant is evidence of a potential test gap, not proof of a bug in the original application.

Every exclusion shows location, mutation, rationale, approver identity and approval time. Only the developer approves exclusions; pending decisions are never implicitly waived.

## Overall outcomes

Every reported result has exactly one primary outcome. Decide in this order and take the first that applies; list every other applicable cause as a secondary cause.

| Order | Outcome | Applies when |
| --- | --- | --- |
| 1 | `STOPPED` | A precondition blocks all executable work in the authorized scope: missing request fields, failing, flaky or zero-discovered baseline tests, no usable isolation, no approved and available tool for any language in scope, a production-access risk. |
| 2 | `NOT-APPLICABLE` | Scope inspection establishes no applicable mutation targets or operators in the authorized scope (for example documentation-only or purely non-behavioral changes). No mutation-based test-quality claim is made. |
| 3 | `INCOMPLETE` | Budget exhaustion, cancellation, technical failure, unresolved execution errors, unprocessed agreed scope, unsupported regions not explicitly excluded, a language stopped while another proceeded, or no valid result because every candidate was invalid. |
| 4 | `NEEDS-DECISION` | All independent work is complete or safely paused and developer decisions remain: survivors, candidate equivalents, timeouts, proposed scope expansions, exhausted attempts, test tasks awaiting approval. |
| 5 | `PASS` | The agreed procedure is complete, required baseline tests pass, and no unresolved finding or unapproved gap remains. |

Example: budget-exhausted work with pending survivor decisions is `INCOMPLETE` with the decision counts as secondary information, not two primary outcomes.

`NOT-APPLICABLE` is never a fallback for missing tests, unsupported languages or regions, failed tools, or all-invalid mutants.

### PASS presentations

`PASS` has two presentations, never additional statuses:

- `PASS` — no approved deviations.
- `PASS — with developer-approved deviations`, always visibly labeled, listing each deviation (scope, reason, approver, time).

Eligible deviations: accepted unexecuted scope, accepted-risk and equivalence exclusions, standing exclusions from project standards, and other eligible limitations the developer explicitly accepts. The underlying evidence (unexecuted, error, survivor) stays recorded. Baseline-test health, evidence integrity and isolation are never deviations.

A hardener `PASS` does not overrule a real correctness, security, standards or requirement finding of the review, and a hardening deviation does not erase a blocking review finding.

No percentage, including 80%, is a passing gate. An unresolved critical behavior gap prevents `PASS` at any kill rate, and killed mutants never compensate for unprocessed findings.

## Score

The score is descriptive. Per language, show the tool's native result and its definitions, then the raw counts and, when comparable:

- **Executed valid** = killed + survived + timeout + candidate-equivalent + excluded-equivalent + excluded-accepted-risk.
- **Raw kill ratio** = killed / executed valid.
- **Adjusted score** = killed / (executed valid − excluded-equivalent − excluded-accepted-risk). With a zero denominator the adjusted score is `N/A`, never 100%.

Invalid, error and not-executed mutants are outside both ratios and are always listed with their counts. Show executed/planned next to every score, so a 100% adjusted score never implies full execution. Do not aggregate percentages across languages or tools with different definitions; show each with its own denominator.

If every valid executed mutant is an approved exclusion, the result is `PASS — with developer-approved deviations` with adjusted score `N/A`. If there is no valid result because every candidate was invalid, the result is `INCOMPLETE`, never `PASS`.
