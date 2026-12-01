# Mutation scope

The review diff and the mutation scope are different things. The review diff is what Standards and Spec judge; the mutation scope is the application code whose behavior hardening exercises. State both in every result.

Test sources are never mutation targets in either mode. Generated code, third-party dependencies (including vendored copies) and separate repositories are excluded unless the developer separately authorizes them.

## `diff-and-impact` (ticket review)

1. **Start from the whole ticket diff**: every commit from the original ticket base to the checkpoint, including earlier checkpoints and CodeRabbit repair cycles. Never substitute the latest commit.
2. **Find directly affected behavior** by inspecting the current code: callers and callees whose behavior the change alters, changed signatures and their direct users, configuration or schema read by changed paths. A diff is not a dependency graph, and an earlier run's checked-file list is not one either.
3. **Bound it** by the ticket's actual change and impact. Do not traverse imports, callers or libraries recursively. Unchanged connected functions or classes beyond the direct impact are proposed expansions that need developer approval (exact additions, causal reason, qualitative confidence with evidence, expected extra time; never an invented probability).
4. When uncertainty requires wider revalidation, widen only inside the authorized scope. When that is not enough, report the uncertainty and ask. Never switch to `full` and never enter custom libraries beyond the authorized ticket scope on your own.

### Special cases

| Change in the ticket diff | Mutation scope |
| --- | --- |
| Test-only change | Identify the application behavior the changed tests exercise and mutate that application code, never the tests. Ask when the mapping is uncertain. |
| Pure move or rename with unchanged behavior, use, tests and conditions | No new mutation targets from the move itself. Do not mutate unchanged moved code merely because it has no mutation history. (In `full` it remains eligible.) |
| Deleted code | Not restored and not mutated. Examine the deletion's impact on surviving code and target that surviving code when it is affected. |
| Documentation only | `NOT-APPLICABLE` after confirming that no executable behavior is affected. |
| Configuration or schema change | May change application behavior even when no function body changed. Identify the code that reads it; explain limits and ask a bounded question when the impact is unclear. |
| Message-only commit amendment | Content identity is unchanged, so earlier results on that content stay applicable. |

## `full` (release review)

Analyze all agreed application code maintained by the team within the project, including internal libraries and eligible unchanged code. Exclusions are limited to the ones above and to developer-approved exclusions. Do not silently exclude code that is hard to mutate. Report unsupported, uncovered, excluded and unfinished regions separately, per language.

## Languages

Only languages inside the chosen scope are analyzed. Keep evidence, counts and scores separate per language: a complete Go result never hides unprocessed Python scope, or the reverse.
