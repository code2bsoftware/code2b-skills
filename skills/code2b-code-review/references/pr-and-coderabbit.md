# Push, PR and CodeRabbit (step 9, after the recorded pass)

Ticket reviews only. The main session runs this flow as the coordinator of the review, without being called again: it waits for the developer's push, asks PRBot for the PR, waits for CodeRabbit and processes its result.

- `prwatch` = `python3 -I <code2b-code-review skill dir>/scripts/prwatch.py`, run from the repository root. It reads Git and GitHub, and writes only the git-ignored state in `.code2b/review/`. It prints one JSON object with `outcome`.
- Run `prwatch push`, `prwatch coderabbit` and a `prwatch pr` with `--timeout 1800` with the Bash tool's `run_in_background: true`, then end the turn. The session wakes up when the command ends. Never poll or sleep in between.
- This workflow never pushes application code and never creates a PR itself.

## Flow

1. **Full success:** the pass is recorded (`c2bviz review-passed record`, SKILL.md step 9).
2. **Wait for the push.** Tell the developer to push the branch, and always add this line: `The session continues by itself only on an Opus model. Run /model opus now if the session uses another one.` Start `prwatch push --ticket <id> --branch <branch> --head <HEAD>` in the background and end the turn. On the default branch or a detached HEAD, start nothing and say why.
3. **The push arrived** (section 1). Look for an open PR of the branch: `prwatch pr --ticket <id> --branch <branch> --timeout 0`. A `timeout` with `last_error` says nothing about the PR: run it again without `--timeout 0`, and use the manual way when the error stays.
4. **No open PR:** ask PRBot (section 2).
5. **PR open:** its head is the pushed head; otherwise use the rows `moved` and `diverged` of section 1. Write the PR description (SKILL.md step 9, "Write the PR description").
6. **Wait for CodeRabbit.** Start `prwatch coderabbit --ticket <id> --pr <number> --head <head>` in the background, say that the session continues by itself, and end the turn.
7. **The check ended:** read the result (section 3).
8. **Zero findings:** record the clearance and continue with [final-human-review.md](final-human-review.md) section 2.
9. **Findings:** hand them on (section 4).
10. **Every finding closed and at least one fix made:** ask about the new final review (section 4, point 6).

Every turn after a background command ended starts with the check in SKILL.md, "Model and effort".

## Where to continue

After a pause, a timeout, or in a new session, run `prwatch status --ticket <id>`:

| State | Continue |
| --- | --- |
| `none`, or `head` is not HEAD | step 2 |
| any `running` with `watcher_running: true` | start nothing; say that the session is still waiting, and end the turn |
| `push`: `running` without a watcher, or `timeout` | step 2 |
| `push`: `pushed`, or `moved` with `log_only: true` | step 3 |
| `pr`: `running` without a watcher, or `timeout` | step 3 |
| `pr`: `open` | step 5 |
| `coderabbit`: `running` without a watcher, `timeout` or `not-reviewed` | step 6 |
| `coderabbit`: `finished` or `skipped` | step 7; reading the result again changes nothing |
| `push`: `moved` with `log_only: false` or `diverged`; `coderabbit`: `head-changed` | the action in the tables below |
| any `error` | run that command once more; when it fails again, use the manual way |

Never repeat a finished step: no new checkpoint, no new review, no second PRBot message.

A background command of another live session holds the watcher (`already-running`): start nothing and end the turn.

## 1. After the push

| `push` outcome | Action |
| --- | --- |
| `pushed` | step 3 |
| `moved`, `log_only: true` | the added commits change only the project logs. Continue with the new head (`remote_head`); when it is not in the local branch yet, run `git merge --ff-only <remote_head>` first |
| `moved`, `log_only: false` | stop: the added commits need a new final review. Name them |
| `diverged` | stop, show both commits, change nothing |
| `timeout` | say that nothing was pushed within 30 minutes and that `code2b-code-review <ticket>` continues from here |
| `error` (exit code 2) | the manual way |

The branch may be pushed already when the review ends; `push` then returns at once.

**Manual way**, for an `error` of any `prwatch` command or of `gh repo view` (for example `gh` is missing or not signed in): show the reason and start no more watchers. The developer pushes, opens the PR through PRBot in Slack and comes back to this session when CodeRabbit has finished. Then continue at step 7. When the PR description cannot be written, show its text for the developer to paste.

## 2. PRBot

1. **Already asked:** `prwatch status` shows a `prbot` record. Send nothing and wait as in point 6.
2. **Slack usable?** The "Integrations" section of `docs/CODING_STANDARDS.md` records the PR Slack channel and PRBot, and Slack MCP is connected in this session. Otherwise send nothing, name the missing part, ask the developer to open the PR with PRBot in Slack, and wait as in point 6.
3. **Compare link:** `https://github.com/<owner>/<repository>/compare/<default branch>...<ticket branch>?expand=1`, with the values from `gh repo view --json owner,name,defaultBranchRef`.
4. **Send:** call `code2b-report` action 13 (SKILL.md, "Calls to other code2b skills") with a request that validates against its `schemas/pr-request.schema.json`. Ask the developer nothing. Record the result at once: `prwatch prbot --ticket <id> --result sent --message <link>`, or `--result unconfirmed` when the send was not confirmed. A send that certainly failed is not recorded: continue as in point 2.
5. **Wait:** `prwatch pr --ticket <id> --branch <branch>` (2 minutes; PRBot normally needs seconds). `open`: step 5.
6. **No PR yet:** after point 5 timed out, read the thread of the PRBot message and show PRBot's reply word for word, or say that it did not answer. Never send the message again. Ask the developer to open the PR in Slack. In all cases, run `prwatch pr … --timeout 1800` in the background and end the turn. When that ends without a PR, say so and that `code2b-code-review <ticket>` continues from here.

A closed or merged PR is not an open PR. When the only PR of the branch is merged (`gh pr list --head <branch> --state merged`), stop and say so instead of asking PRBot.

## 3. CodeRabbit result

| `coderabbit` outcome | Action |
| --- | --- |
| `finished` | read the findings of this head |
| `skipped`, and every commit after the last commit CodeRabbit reviewed changes only `docs/history/` or `docs/retrospective/` | the result of that last review counts for this head: read its findings |
| `skipped` otherwise | not reviewed: show the check title. No clearance |
| `not-reviewed` | not reviewed: show the check title (for example `Review rate limited`). No clearance |
| `head-changed` | apply the rows `moved` and `diverged` of section 1 to the new PR head (`pr_head`) |
| `timeout` | say that CodeRabbit has not finished within 30 minutes and that `code2b-code-review <ticket>` continues from here |

**A successful check is never zero findings.** CodeRabbit's check also ends with `success` when it posted findings.

**The last reviewed commit** of a skipped head: go back from the head through its parents while each commit changes only the two log folders, and take the first one whose `CodeRabbit` check has the conclusion `success` (`gh api "repos/{owner}/{repo}/commits/<sha>/check-runs?check_name=CodeRabbit"`). Another kind of commit in between, or none found: "`skipped` otherwise".

**Not reviewed:** tell the developer to start CodeRabbit again on the PR. When they say that it runs, continue at step 6. Write nothing on the PR yourself, except the description block.

**With CodeRabbit MCP** (recorded in "Integrations" and its tools present in this session), read only:

1. Read the review status of the PR. Two facts are required: the review is completed, and its target commit is the head (or the last reviewed commit of a skipped head). When one is missing, the result is not readable: use the way without MCP.
2. Read the findings, every page. A finding counts when it belongs to that review, or when it is still open from an earlier review and the ticket's handoff file does not record it as closed.

CodeRabbit documents the tools `get_pull_request_review_status` (fields `status`, `target_commit_sha`, `head_sha`) and `list_pull_request_review_findings` (`next_cursor` for the next page). Check the names and fields the session really exposes before you rely on them. **Never use a write tool:** do not request, start or cancel a review, and do not reply to or resolve threads.

**Without CodeRabbit MCP, or when it fails:** say so and ask `### **CodeRabbit finished its review of <short SHA>. How many findings did it report? Paste its "Prompt for AI agents" when there are any.**` Pasted findings are `developer-supplied`.

**Zero findings:** run `c2bviz clearance record --completed --findings 0` with `--source fetched` (or `developer-confirmed`, with the developer's words) and evidence that names the review and, for a skipped head, the reviewed commit. Continue with [final-human-review.md](final-human-review.md) section 2 without a question.

## 4. Findings handoff

1. Start `code2b-ticket-review` in a subagent (SKILL.md, "Calls to other code2b skills"). The request holds:
   - `source: coderabbit-findings` and `caller: code2b-code-review final-review coordinator`;
   - the PR, the ticket, the branch, the head and the original ticket base;
   - every finding with its ID or link, original severity, commit, description, proposed fix (when there is one), file and symbol, and `fetched` or `developer-supplied`.
2. Leave out findings that the ticket's handoff file already records as closed, by their ID.
3. Show the subagent's questions to the developer word for word, and return the exact answers.
4. Take back every finding record with its status.
5. **Findings still open:** list them with the next step for each. Approved `elevated` fixes are made together with the developer through `code2b-implement <ticket>`; it returns here after the last one.
6. **Every finding closed, at least one fix made:** ask `### **All CodeRabbit findings are closed. Start the new final review of <ticket> now?**`
   - Yes: start the ticket review from step 1 in the main session. This yes is the developer's explicit invocation.
   - No: say that `code2b-code-review <ticket>` starts it later.
7. **Every finding closed without any fix** (all rejected, duplicate or not applicable): start no review and ask nothing about one. The head is not cleared; tell the developer that CodeRabbit must finish a review of this head with zero findings.
