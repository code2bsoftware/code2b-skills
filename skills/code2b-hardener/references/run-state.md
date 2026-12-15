# Run state, identities, reuse and budget

## Layout

```text
.code2b/hardener/runs/<run-id>/
    manifest.json          # resumable state, schema: ../schemas/manifest.schema.json
    reports/               # machine results per mutant and per tool run
    logs/                  # raw tool and test output
```

`.code2b/` is git-ignored local state (set up by `code2b-setup-project`); it is never staged or committed by this workflow. Project policy decides any CI artifact retention. The snapshot and workers live in a run-owned temporary directory outside the working tree; the manifest records its path so cleanup touches only what the run owns. A release-review implementation handoff, when one exists, is `.code2b/hardener/runs/<run-id>/implement_handoff.md` (written by `code2b-implement`).

Run ID: `<diff|full>-<UTC timestamp YYYYMMDDTHHMMSSZ>-<first 8 characters of the snapshot tree ID>`. The same run ID continues across repair cycles and resumption within one review. A new review that continues earlier work gets a new run ID with `parent_run_id` set.

## Identities

- **Content identity**: the git tree ID of the analyzed content. For a commit, its tree. For authorized uncommitted content, build the tree with a temporary index so the developer's index is untouched: `GIT_INDEX_FILE=<tmp> git read-tree <commit>`, `GIT_INDEX_FILE=<tmp> git update-index --add <authorized paths>`, `GIT_INDEX_FILE=<tmp> git write-tree`. A commit SHA alone is not an identity; a message-only amendment keeps the tree and therefore the identity.
- **Execution identity**: tool and version, profile hash, exact commands and flags, runtime versions, lockfile hashes, service images or versions, relevant environment variable names. Never store secret values.
- **Mutant identity**: stable across line shifts: language, file path, enclosing symbol, operator, original and replacement text, and ordinal of that mutation within the symbol. Line numbers are informational only.
- **Finding identity**: the stable behavior gap a group of mutants shows. Attempt counts and decisions attach to it.
- **Record identity**: run ID + record revision + event. Used by `code2b-report` to prevent duplicate history entries.

## Manifest

The manifest must allow safe continuation: stable mutant identities, statuses with provenance, findings with attempts, decisions with approver and time, task states, snapshot / configuration / environment identities, owned active processes, the budget ledger and the record history. A checked-file list alone is never sufficient. Validate it against [`../schemas/manifest.schema.json`](../schemas/manifest.schema.json) after every write.

## Reuse and revalidation

An earlier result may be reused only when all of these provably match for that mutant: mutant identity, the affected application behavior, the relevant tests, fixtures and shared helpers, configuration, operators and tool version, and dependency and environment conditions. Identical mutant source alone is not enough: a new test can kill an old survivor even when the application code is unchanged.

After an approved test repair the affected set includes at least:

1. the target mutants of the repaired findings;
2. every mutant whose relevant tests, fixtures, helpers, configuration or environment changed;
3. every mutant previously killed by a test that changed;
4. every open survivor the new or changed tests may now reach.

Cheap execution is not a reason to re-run unaffected mutants. Re-execute exactly the affected set and reuse every other result with recorded provenance; state the re-executed count and that the rest was reused. A killed mutant's relevant tests are its recorded killing tests. A changed test file that also holds other tests does not make every mutant affected, and a changed environment identity always does.

When the affected set cannot be identified reliably, widen within the authorized scope; when sufficient widening would exceed it, ask instead of expanding to the whole application.

Record provenance for every reused result (source revision, snapshot tree, the identity checks that matched). Prior scores stay as history when relevant code or business behavior changed. Reassess affected old exclusions; never grandfather them automatically. History prose without the detailed evidence it points to is never proof for reuse.

## Attempts

An **attempt** is one developer-approved test task for a finding that `code2b-implement` completed, after which the finding is still not resolved (the target mutant survives, or the test does not fail for the intended reason). At most two unsuccessful attempts per finding; then ask the developer whether to authorize further work, investigate, or accept an exclusion. Attempts carry across resumption and parent runs. Stop earlier when the requirement is unclear or the fix would need application changes. Independent safe mutation work continues meanwhile.

## Budget ledger

Budgets apply per review execution, not as project-wide gates:

| Mode | Initial authorization | Extension |
| --- | --- | --- |
| `diff-and-impact` | at most 15 active minutes | for an important ticket, propose up to 30 minutes with developer approval; anything further needs explicit approval |
| `full` | at most 60 active minutes | adjustable by the developer |

Per-mutant timeout: `max(30 s, 3 × T + 10 s)`, where `T` is the measured unmutated duration of the same steps a mutant run uses; developer-adjustable. These are operational defaults, not proven optimal values.

- Measure wall-clock active time per phase; parallel workers count once, not summed.
- **Counted:** baseline verification, preparation, execution, classification, post-repair checks.
- **Recorded but not counted:** waiting for developer decisions, the delegated `code2b-implement` step.
- Repairs never reset the remaining budget.
- Never launch a mutant whose timeout could overrun the remaining authorization; a long per-mutant timeout never silently extends the total.
- At the limit: launch nothing more, stop owned active processes, save results, request an extension. A mutant interrupted by the total limit is `not-executed` with reason `budget`, never `timeout`.

## History payload

Returned to the coordinator for `code2b-report`. One summary per run record revision; counts for ordinary killed mutants, concise identities for exceptions and open findings:

- timestamp with timezone; ticket ID, or `N/A` plus release label for a ticketless release, or `N/A` plus the polish run ID for a polish review;
- run ID, record revision, parent run ID, and the event: `review-concluded`, `review-paused`, `cancelled` or `interrupted` (the coordinator confirms which applies when it requests the record);
- source identity (tree, commit if applicable), review baseline and candidate;
- mode and mutation scope;
- tool and profile identity per language;
- primary outcome, secondary causes, deviation flag and each deviation (scope, reason, approver, time);
- counts per language and category, planned / executed, raw and adjusted score or `N/A`;
- durations: counted active time, authorized budget, uncounted waits and implementation time;
- unfinished scope;
- brief exception and decision records (mutant or finding ID, location, reason, approver, time);
- pointer to the raw evidence (`.code2b/hardener/runs/<run-id>/`).

No secrets, no per-killed-mutant prose.
