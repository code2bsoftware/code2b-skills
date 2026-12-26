# Session files, commands and event lifecycle

## Layout (all git-ignored under `.code2b/`)

```text
.code2b/visualize/
  clearance/<ticket>-<head12>.json   CodeRabbit clearance of a reviewed head (fetched or developer-confirmed)
  passed/<ticket or run>-<head12>.json   full-success final or polish review of a head (resume marker; polish: required before build)
  inputs/<ticket or run>.json        build input written by the agent
  sessions/<ticket or run>-<key10>/  one review session = repository + ticket (or polish run) + base + head
    review.json      diff, blocks, diagram, clearance (built; read-only for the page)
    state.json       page state: drafts, opened blocks, expanded sections, scroll, submission
    references.json  references the developer confirmed for elevated items (written by `reference record`; survives rebuilds)
    server.json      local server port, token, pid, owning Claude Code session
    server.log       page requests
    events/<id>.json            immutable Approve event (comments with original text)
    events/<id>.progress.json   coordinator progress: pending → processing → failed | done
    events/<id>.notify.json     result of the wake-up line to the owning session
```

Original comment text exists only in the event file. It stays local so retries never lose feedback; the shared log receives summaries only.

## Commands

| Command | Purpose |
| --- | --- |
| `clearance record --ticket T --head H --source fetched\|developer-confirmed --completed --findings 0 --evidence "<text>" --by <developer>` | Records clearance. Refuses anything but a completed review with zero findings. An existing record is returned unchanged, so nobody is asked twice. |
| `clearance show --ticket T --head H` | `cleared: true` with the record, or `false`. |
| `review-passed record\|show --ticket T \| --polish RUN [--head H] [--base B]` | Full-success marker for a head: final ticket review, or polish review (required before a polish build). |
| `elevated --ticket T [--base B --head H]` | High-risk items with references from the handoff file and the change log. With `--base` and `--head` it also merges the session's confirmed references (they win: `reference_source: "session"`); old "Correction of" entries are still read (`"correction"`). |
| `reference record --ticket T --base B --head H --index N --reference "<path>::<symbol> (added\|modified\|deleted)[; ...]" --confirmed-by "<developer>"` | Stores the reference the developer confirmed for High-risk item N in the session's `references.json` (created if the session does not exist yet). The reference must parse. Same value: `unchanged`; different value: `replaced`. Rebuild afterwards. `reference show` lists them. |
| `imports --base B --head H` | Draft import graph for the ticket diff. |
| `build --input F` | Builds or rebuilds the session; prints `session`, `blocks`, `approve_blocked_by`. |
| `serve --session S` | Local page server on 127.0.0.1 (run in the background by the calling session, never by the subagent that built the page). |
| `open --session S` | Opens the page in VS Code (Simple Browser) or explains why not. |
| `status --session S` | Gate reasons, submission, progress, notification, drift. |
| `pending [--ticket T \| --polish RUN]` | Sessions in this repository and their submission status. |
| `event show\|claim\|summaries\|payload\|changes\|publish\|done\|fail\|supersede --session S --id ID` | Coordinator steps, see below. |
| `install-opener` | Builds and installs the VS Code opener extension. |
| `stop --session S` | Stops the page server. |

## Server

- Binds 127.0.0.1 on a random port. The page URL carries a random token in its fragment; every API call needs it. Requests with another Host or a cross-site Origin are refused.
- `PUT /api/state` merges: opened blocks are a union, expanded sections and scroll keep the newest value, comments keep the newest edit per comment ID (deletion is a tombstone). Comments are frozen once a submission exists.
- `POST /api/approve` checks the gate and every comment's lines on the server side, then writes the event. A second call returns the existing submission (`duplicate: true`).

## Approve wake-up

Claude Code gives each session an inbox socket and exports `CLAUDE_CODE_MESSAGING_SOCKET` and `CLAUDE_CODE_MESSAGING_TOKEN` to commands that session runs (cross-session messaging, Claude Code 2.1.224 or later). The calling session (the `code2b-code-review` coordinator or `code2b-polish`) therefore runs `serve` itself, with the command `code2b-visualize` returned; never the subagent that built the page. A server started by the calling session inherits them and, after writing the event, sends one authenticated line: the submission ID, the session path and the `event show` command, never comment text. An idle session starts a new turn with it; it arrives marked as coming from another session, not from the developer. The event file, not the message, is the authority.

Verified with Claude Code 2.1.333 on Linux: the line arrives in the owning conversation. The message format after the documented auth line comes from Claude Code's own debug output (`{"type":"user","message":{"role":"user","content":"…"}}`), not from the public docs. Inbound messages can be held by the session's `crossSessionInbound` setting; then the page keeps showing "waiting", and the event waits for the coordinator's next turn (`pending`).

## Event lifecycle (coordinator)

1. `event show` → read the event; `event claim` → status `processing` (a `done` event reports done and stops).
2. No comments → `event done`.
3. Summaries → `event summaries --file <json {entry_id: summary}>`. Stored once; a retry reuses them.
4. `event payload` → the `append-review-comments` request for `code2b-report`.
5. `event changes` → the facts for the ticket's one change entry (ticket mode only): `approved_at` (the Approve time, `MM-DD-YYYY HH:MM` local) and `approved_at_iso`, `docs` (paths of `docs/` changed between base and head with `added|modified|deleted`, without `docs/history/`, `docs/retrospective/` and `docs/*_implement_handoff.md`), the session's confirmed `references`, and the `handoff` path. The coordinator adds the interview fields and invokes `code2b-report` (`append-code-changes`).
6. `event publish` → commits the new entry files in `docs/retrospective/human-review-comments/` (one file per comment) and the ticket's entry file in `docs/history/code-changes/` in one commit (`git commit --only`, message `<TICKET>: Log final review (<submission>)`), verifies the commit touches nothing else, pushes without force to the branch's upstream. Entry files are named `<YYYYMMDD-HHMM>-<ticket>-<person>[-N].md` and hold one entry each. The same commit sweeps in the ticket's other new entry files: files added to `docs/retrospective/doc-issues/`, `docs/history/diff_mutations/` or `docs/history/full_mutations/` whose entry names the ticket, `none` or `N/A` (`swept`). Anything else (an edited or deleted entry file, another ticket's entry, an ignored file, an old single-file log) is left out and named (`left_out`), never a failure. With no comments the entry is committed alone. The change entry must name the ticket with the Approve time as its `Date`: a new entry file, or the ticket's own unmerged entry file rewritten in place (`code2b-report` action 1, `replace`). Every other entry file stays unchanged: an edited, deleted or new entry file of another ticket, or an edited or deleted comment entry file, is refused (append-only). When HEAD already holds an entry for the ticket without a `Docs` field (old trigger), nothing is required or written for it; with no comments publish returns `skipped` (`keep-legacy`). Resumes: already committed → push only; already pushed → verify only.
7. `event done` → refuses while HEAD or the pushed upstream holds no change entry for the ticket, comments are not pushed, or the branch differs from the reviewed snapshot (no file under `docs/history/` or `docs/retrospective/` counts as a difference, and a rebase that keeps the ticket's diff is no difference); otherwise status `done`, and the page shows "Ready to merge".
8. Any failure → `event fail --detail "<what failed>"` (publish records its own failures). The page shows the failure; the comments stay in the event.

## Polish mode lifecycle (`code2b-polish`)

The page's button is "Finish visual review" and writes the same immutable event (type `code2b-visualize/polish-visual-review`, with `mode` and `run`). There is no gate: comments are optional and nothing must be opened.

1. `event show`, `event claim`.
2. No change requested → `event done`: refuses when HEAD moved from the polish base or a reviewed path no longer matches the snapshot; otherwise status `done`, and the page says that Claude Code continues with the polish commit, which the lead pushes.
3. A change requested and approved in `code2b-polish` → after the change and the new polish review, `event supersede --detail "<why>"`: status `superseded`; this snapshot is never finalized.
4. `event summaries`, `event payload`, `event changes` and `event publish` are refused: polish comments are never logged or pushed.
