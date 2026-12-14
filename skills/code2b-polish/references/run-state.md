# Polish run state

Local workflow state under the git-ignored `.code2b/polish/<run-id>/`. It lets a stopped run resume and gives `code2b-code-review polish` its inputs. It is never committed, never a log, and never a record of rejected ideas: it is deleted only by the lead, and its content has no effect on later runs except to resume this one.

```text
.code2b/polish/<run-id>/
  handoff.md            the run: base, sources, proposals and approvals, changed files, review cycles, next step
  sources.json          logtool entries output for each source folder, captured in Step 4 (entry paths and hashes)
  plan.json             the finalization plan: a polish-records request (stage finalize)
  implement_handoff.md  only when the review delegates an approved hardener test task to code2b-implement
```

Run ID: `polish-<UTC YYYYMMDDTHHMMSSZ>-<first 8 characters of the base commit>`, for example `polish-20261202T101500Z-4f3a9c21`.

## handoff.md

Fields as Markdown list items; sections in this order. Update it after every approval, change, review cycle and stop.

```markdown
# <run-id>

- **Lead:** <name>; verified this session as <provider> user <ID> in workspace <workspace> (<how>), <recorded lead | company rule owner>, or "not verified: <reason>"
- **Base:** <commit SHA> on branch <branch> (the only branch the `lead-dev polished` commit may go on)
- **Pre-existing changes:** <paths with uncommitted changes at the start, excluded from polish>, or None
- **Sources:** sources.json, captured <MM-DD-YYYY HH:MM>
- **Selected entries:** <entry path (status at start)>, one per line
- **Risk:** <documents only | configuration and checks | application code>, with the paths that decide it
- **Status:** analyzing | proposing | applying | in review | visual review | finalizing | stopped (<reason>) | finished

## Requirements

### P<n>: <short title>
- **Evidence:** <entry identities and quotes; code or configuration checked>
- **Decision:** proposed | approved by <lead> at <MM-DD-YYYY HH:MM> ("<the lead's words>") | declined ("<reason>") | deferred | blocked (<obstacle>)
- **Approved change:** <the exact approved text or diff, or the path of a patch file in this folder>
- **Targets:** <files>
- **Applied:** <yes, files> or no
- **Verification:** <command> → <result>, on <content>

## Changed files
- <path> (P<n>[, R<n>])

## Review cycles
- Cycle <n>: snapshot <commit> tree <tree>; Standards <result>; Spec <result>; checks <result>; hardening <run ID, outcome>; outcome <full success | failed | incomplete>; findings <ids>

## Repairs
### R<n>: <short title>   (review finding, or route B repair of a check finding)
- same fields as a requirement

## Visual review
- <declined | session path, submission, outcome (done | superseded by cycle <n>)>

## Next step
<one line>
```

`P` and `R` items are the **approved requirements** the review's Spec axis checks. A declined or deferred item stays in this file so the run can finish its records; it never becomes a rule.

## plan.json

A `polish-records` request as defined by `code2b-report/schemas/polish-records-request.schema.json`, stage `finalize`:

- one `status_updates` item per processed code-changes entry, naming its entry path (`file` and `entry`) and hash from `sources.json`, its current status as `from`, the final status as `to`, and the reason for `declined`, `blocked` and `half-done`;
- one `removals` item per processed retrospective entry (finished or declined), naming its entry path under `docs/retrospective/doc-issues/` or `docs/retrospective/human-review-comments/` and its hash from `sources.json`; applying it deletes that file;
- a `status_updates` item for each retrospective entry that stays with remaining work (`half-done`, `blocked` or `unfinished`, with what remains);
- `review`: `{"result": "pass", "snapshot": "<reviewed snapshot commit>"}`, or `{"result": "not-required", "snapshot": null}` when the run changes nothing else.

Keep it current with every decision. The polish review receives it and checks it against the dispositions.
