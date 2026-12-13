# What a checkpoint stages under `docs/`

Ticket reviews only. Every checkpoint of a ticket review follows these rules: the first one (Process step 1), a naming checkpoint ([naming-fixes.md](naming-fixes.md#3-flow) step 6) and a hardener repair checkpoint ([hardening-loop.md](hardening-loop.md#5-verify-the-repair)). A checkpoint commits the verified ticket changes, the ticket's own `docs/` changes and the logs left pending by earlier runs, so other developers get them with the ticket's branch. It never takes a log that is written after it.

"Logs" means the five files of the project log layout: `docs/history/code-changes.md`, `docs/history/diff_mutations.md`, `docs/history/full_mutations.md`, `docs/retrospective/doc-issues.md` and `docs/retrospective/human-review-comments.md`. `logtool` below means `python3 -I <code2b-report skill dir>/scripts/logtool.py`, run from the repository root.

## 1. Inspect

Before staging, run `git status --porcelain -- docs/` and `logtool pending --ticket <ticket-id>`. `pending` reports per log whether its uncommitted change is a pure append to HEAD (`new` or `append`) or not (`edited`, `deleted`), the entries it appends, the ticket each entry names, and the `foreign` entries (another ticket, or no Ticket field).

## 2. The rules

1. **Default.** Stage every changed, new or deleted file under `docs/` by path, together with the verified ticket changes, unless a rule below says otherwise. Never with a stage-all command (`git add -A`, `git add .`, `git commit -a`).
2. **Pending logs.** Stage `docs/retrospective/doc-issues.md`, `docs/history/diff_mutations.md` and `docs/history/full_mutations.md` when `pending` reports a pure append (`new` or `append`).
3. **Whose entries.** Stage a pending log append without a question when every appended entry names this ticket, `none` or `N/A` (the doc-issue `Ticket` field; the mutation record heading `## <TICKET-ID or N/A> — Run …`). Name each such file and its entry IDs in the checkpoint report.
4. **Ask instead of staging** in these cases. Ask one batched question, `### **Include these docs/ changes in the <ticket-id> checkpoint?**`, and list each path with the reason it was held back:
   1. a project document that is not in the handoff's **Changed files** and that the ticket text does not require;
   2. a rule document: anything under `docs/adr/`, `docs/CODING_STANDARDS.md` or `docs/GLOSSARY.md`. Only `code2b-polish` changes them, and it commits its own work;
   3. a pending log entry that names another ticket, or no ticket field (`foreign` in `pending`);
   4. a log change that is not a pure append (`edited` or `deleted`). Only `code2b-polish` rewrites entries.

   Ask before the checkpoint commit, and create it after the answer: Yes → stage the listed files with the rest. No → leave them in the working tree, untouched. Never stash, discard or reset them. Until the answer, stage none of them and commit nothing.
5. **Logs written after the checkpoint never join it.** The mutation-history record of this review is committed in its own log-only commit (SKILL.md "Reporting"). The Approve logs go into the `event publish` commit. Never amend a log into a checkpoint: that changes the tree the hardener certified.
6. **Never staged, no question:**
   - `docs/*_implement_handoff.md`: git-ignored workflow state. If one is not ignored, still never stage it, and tell the developer that `code2b-setup-project` must add the ignore rule;
   - any git-ignored path;
   - `docs/history/code-changes.md` and `docs/retrospective/human-review-comments.md`: the Approve commit owns them, and `event publish` needs their commit to come after the reviewed head. Report a pending change to them; do not stage it;
   - `docs/COMPANY_STANDARDS.md`: only `code2b-setup-project` replaces it, by a verbatim re-import of a newer approved version, which the developer commits on its own. Report the change;
   - anything under `.code2b/` (outside `docs/`, never staged).
7. **Reviewed content.** The project logs are records, not ticket content. The axes' diff leaves them out: `git diff <base>...<checkpoint> -- . ':(exclude)docs/history/' ':(exclude)docs/retrospective/'`. The non-empty check of Process step 2 uses that diff. Pending logs alone are not ticket changes: when nothing else is left to checkpoint, create no checkpoint and leave the logs pending.

## 3. When each log is committed

| Log | Written | Committed |
| --- | --- | --- |
| `doc-issues.md`, from an initial ticket review on the ticket's branch, or from PR findings mode | end of that run | its log-only commit (`code2b-ticket-review`) |
| `doc-issues.md`, from an initial ticket review on another branch, from `code2b-tickets` or from a developer report | when reported | pending; the next checkpoint (rule 2) or the Approve commit |
| `diff_mutations.md`, ticket review | when the review returns its result | its log-only commit, after the step 9 amendment on full success (SKILL.md "Reporting") |
| `diff_mutations.md`, polish review; `full_mutations.md`, release review | when the review returns its result | pending; the next checkpoint (rule 3: the heading names `N/A`) or the Approve commit |
| `code-changes.md`, `human-review-comments.md` | Approve | the `event publish` commit |

## 4. Edge cases

- **The ticket review ran on the default branch, then the developer created the ticket branch.** The pending doc-issue entry follows `git switch -c`; the first checkpoint stages it (rules 2 and 3).
- **An entry of another ticket is pending** (the developer moved between branches): asked (rule 4.3). No → it waits for its own ticket's branch.
- **A pending `code-changes.md` entry** (an Approve that failed half-way): not staged (rule 6). Resume at step 10 instead.
- **A developer-created checkpoint** (Process step 1, "If the checkpoint commit fails"): verify it against these rules; the `docs/` files they allow count as ticket changes.
- **Triage mode and release reviews** create no checkpoint; these rules do not apply.
