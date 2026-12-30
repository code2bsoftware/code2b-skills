# Code2B Agentic Workflow
Release version 0.0.7

Claude Code skills that take a project from setup to a reviewed PR. The skill files are authoritative.

## What's changed in 0.0.7

- **Windows (DEV-1269).** The scripts of `code2b-visualize` and `code2b-code-review` no longer need `fcntl`, which Windows does not have. The skills use `python` or `py -3` where `python3` does not start Python 3, and setup reports a missing Python.
  - On Windows, a click on Approve cannot wake the session. The approval is saved: tell Claude Code in the chat that you clicked.

## What's changed in 0.0.6

DEV-1236, except where a ticket is named. The developer still pushes and merges.

- **The PR opens by itself.** After a full-success ticket review, `code2b-code-review` notices the developer's push and asks PRBot for the PR in the project's Slack channel, unless one is open. Without Slack MCP the developer asks PRBot, and the session continues when the PR is open.
- **CodeRabbit is waited for.** The session watches the `CodeRabbit` check in the background, at most 30 minutes, and continues on its own. Zero findings open the human-review page. A skipped, rate-limited, failed or cancelled review never counts as zero findings. `code2b-code-review <ticket>` continues at the same point later, without a new review.
- **Zero findings must be proven.** CodeRabbit's findings list leaves out findings that stand only in its review text, so the workflow reads both.
- **Findings are processed.** CodeRabbit's findings go to `code2b-ticket-review` by the existing rules. When all are closed and a fix was made, the workflow asks before it starts the new final review.
- **Setup.** `code2b-setup-project` records the PR channel and PRBot, always offers CodeRabbit MCP (each developer with their own account, read-only) and checks `gh`. All are optional.
- **Effort restores itself.** A running review sets its effort back to `high` without a question. It still asks for `/model opus`.
- **Go file names are `snake_case` (DEV-1241).** COMPANY_STANDARDS version 2026-12-26: `personal_token_auth.go` instead of `personaltokenauth.go`, tests in `personal_token_auth_test.go`, and `kebab-case` folders under `cmd/`. Package directories stay joined.
  - A normal file name never ends in a Go build suffix: `handlerjs.go`, not `handler_js.go`.
  - Existing files keep their names until a ticket touches them. A re-run of setup offers each project the new version.
- **A skill for clients (DEV-1194).** `code2b-project-requirements` interviews a client in their own Claude, in their language, and writes the project prompt they send to us. It runs on the client's own model and is not installed for developers. See "Send the requirements skill to a client".

## What's changed in 0.0.5

All of it is DEV-1228.

- **More work handed off.** On a ticket that is not blocked, `code2b-ticket-review` hands every independent `low`/`none` task to `code2b-implement`, however many `elevated` tasks the ticket has. A task that needs an `elevated` one, or edits the same code, waits and is listed with its reason. The `elevated` and waiting tasks follow together with the developer.
- **More than two elevated tasks: the developer chooses.** Work on the ticket as it is, split it, or block it. Nothing is handed off or written before the answer. For a split, `code2b-ticket-review` starts `code2b-tickets` itself: the original ticket keeps the first part, new tickets hold the rest.
- **A missing rule no longer blocks a verified lead.** A `fallback` still blocks the ticket, except when the session's own Linear connection is a recorded lead or a company rule owner. The documentation issue is logged in both cases.
- **Status changes and comments.** A developer can ask `code2b-report` to move a ticket to any status of its team, out of Blocked included, or to post a comment and tag anyone. Both need a preview and a confirmation.
- **PR description.** After every full-success ticket review, `code2b-code-review` writes the description into the ticket's open PR, only between its own markers. Without an open PR it creates none: it saves the text and gives a `gh pr create` command.
- **Fixed model and effort.** Every skill runs on Opus through the alias `opus`: `code2b-code-review` and `code2b-tickets` at effort `high`, the others at `medium`. Any other level or model is refused until the developer sets it. Skills call each other through subagents, so each keeps its own level. Setup reports an outdated Claude Code, because it can start an older Opus.

## What's changed in 0.0.4

- **Own Linear and Slack connections verify identity (DEV-1128).** A lead or a company rule owner is verified only through a Linear or Slack MCP server configured in Claude Code under the developer's own account, never through a claude.ai connector, which everyone signed in to the same claude.ai account shares. An unknown origin verifies nobody.
  - Setup checks that Linear MCP is the developer's own connection; a claude.ai-only Linear keeps setup incomplete. A claude.ai-only Slack is reported as optional and not connected.
  - The first developer to run setup on a project without a recorded lead becomes its primary lead, with the name and Linear user ID from their own `whoami`. A company rule owner running it first is asked who the lead is instead.
  - Setup guides the connection: it adds Linear itself, gives the Slack command to run with `!`, starts the sign-in and verifies the result. It never receives the Client Secret or a token ([`mcp-connections.md`](skills/code2b-setup-project/references/mcp-connections.md)).
- **One file per log entry (DEV-1119).** The five project logs are folders, and each entry is its own file named `<YYYYMMDD-HHMM>-<ticket>-<person>.md`. Merges, including GitHub squash merges, never conflict on new entries, and entries `code2b-polish` removed stay removed. `merge=union` is gone. Setup splits existing log files once, with the developer's approval.
- **Slack MCP is optional (DEV-1118).** Setup requires only Linear MCP. Without Slack, a skill-issue report is returned for the developer to paste into the `agent-skills` channel.
- **Change log written at Approve (DEV-1063).** The ticket's `docs/history/code-changes/` entry is written in the final human review, after Approve, with the Approve time as its date. `event publish` commits it together with the review comments and the ticket's other pending logs, and pushes it.
  - New entries have a `Docs` field listing the `docs/` paths the ticket added, modified or deleted. Old 9-field entries stay valid.
  - A later Approve replaces the ticket's entry while it is not on the default branch.
  - References confirmed on the review page are recorded with `c2bviz reference record`; no new `Correction of` entries.
  - The manual `code-changes` report is only a fallback for an approved head without an entry.
- **Logs are committed (DEV-1077, DEV-1088).** Every log reaches the default branch with its ticket's PR. The workflow still pushes only the Approve commit.
  - The skill that requested a log write commits it on the ticket's branch with `logtool.py commit-logs`; `code2b-report` never commits.
  - The checkpoint stages the ticket's `docs/` changes and its new entry files. Anything else under `docs/` is asked about first.
  - The Approve commit also sweeps new entry files of this ticket, or of no ticket.
  - Setup offers CodeRabbit path filters for the two log directories (optional).
- **Naming fixes before Spec (DEV-1087).** `code2b-code-review` fixes naming findings automatically through `code2b-implement`, before the Spec axis.
  - A name that exists only in this repository's code, and that the ticket introduced or whose declaration it changed, is renamed. An identifier the ticket names is never renamed.
  - Persisted names (DB, JSON, HTTP, env, config, enum, log, metric) get one batched question, never a silent rename.
  - At most two cycles. The final report shows a rename table; pre-existing names go to a non-blocking list.
  - Every checkpoint gets its own imperative commit subject.
- **Project choices (DEV-1076).** COMPANY_STANDARDS marks every project-dependent value as *Default (project choice Qn)*.
  - Setup asks 12 questions ([`project-choices.md`](skills/code2b-setup-project/references/project-choices.md)) and records the answers in a "Project choices" section of `docs/CODING_STANDARDS.md`. For existing code, it proposes each answer from the code.
  - The answers are project rules: ticket review, the `code2b-tickets` docs gate and the Standards axis check against them.
  - COMPANY_STANDARDS has a `Version:` line; a re-run of setup re-imports an outdated copy.
  - The `skill-issues` Slack channel is defined in "Company destinations" of COMPANY_STANDARDS.
  - Company and project rules apply to new and changed code.
- **update-skill tickets (DEV-1089).** `code2b-tickets` offers a third type, `update-skill`, for changes to the code2b skills themselves.
  - It needs no `docs/`, and always goes to the Linear project `code2b-agent-skills`.
  - A scope check fills the ticket's Impact map. The ticket holds every grilling decision, rejected alternatives and a `How to run` section, so a plain frontier model implements it without a second grilling.
- **One command for every eval case (DEV-1123).** `scripts/run-evals.sh <skill>` runs a skill's whole eval suite, including the cases that load sibling skills (see "Run the evals").
- **Implementation table before the automatic handoff.** For a low/none-only ticket, `code2b-ticket-review` still invokes `code2b-implement` automatically, without asking. Right before the handoff it shows a short table of what is implemented now (one row per task). The final reply repeats the table. The developer may ask for a detailed explanation at any time; it is read-only and never stops or changes the implementation. Without `code2b-implement` in the session, the table is still shown and the agent never offers to edit the code itself. PR findings mode does the same for all low/none finding fixes. Review-origin naming tasks from `code2b-code-review` never ask: the coordinator renames and then tells the developer what changed.

## What's changed in 0.0.3

- **Automatic naming fixes (DEV-1034).** `code2b-code-review` fixes naming-only findings on local and private identifiers once per ticket review, through `code2b-implement`, then re-reviews the complete ticket diff. Each rename gets a one-sentence notice, and the final report lists them. If a check fails after the rename, the whole review fails: the developer is asked to discard the rename changes in every file, with no partial keep and no re-review. Without `code2b-implement`, findings stay blocking.
- **Review page (DEV-1035).** In `code2b-visualize`, clicking a diagram node frames its code, Approve sits at the bottom, and a result screen follows Approve. The final review opens only after CodeRabbit has reviewed the pushed head with zero findings.
- **Company rule owners and several leads (DEV-1037).** Alex and Dusan count as verified leads in every project. A project can record several leads; the first is the primary lead.
- **Hardener.**
  - Results certify only the snapshot tree, and a `## Certification` section names any uncommitted paths.
  - A resumed run re-executes only the affected mutants.
  - A tool that isn't installed is proposed with its version marked unverified, never installed or substituted.
- **Hardener test tasks that expose a bug.** `code2b-implement` still writes and runs the approved test, leaves it failing and uncommitted, and records the defect in the handoff. The review coordinator reports the defect instead of looping.
- **Linear comments.** Every item carries the reference the project's comment format asks for.
- **Skill lookup.** User-invoked skills (`i-have-adhd`, `to-tickets`, `wayfinder`, `retro`) ship in `skills/third_party_skills/` and are read from that fixed path, never looked up in the skill list (shared contract item 13 in `code2b-setup-project`).
- **Evals.** Every skill is agent-tested, and 156 of 160 cases pass. Graders now check the full run; the remaining failures come from sandbox limits.

## What's changed in 0.0.2

- **Docs gate in `code2b-tickets`.** An independent subagent checks every draft against the ADRs, CODING_STANDARDS, COMPANY_STANDARDS and GLOSSARY, including indirect conflicts. A Technical ticket that breaks a rule is never created. A verified lead can change the rule through `code2b-polish`; anyone else gets an Urgent Research ticket assigned to the primary lead. Without readable docs, only Research tickets are created.
- **Technical and Research tickets.** `Technical` replaces `Implement`. Technical tickets pick one or more areas (Backend, Frontend, Data, Integration, AI/ML). The areas steer grilling to the details an implementer needs, without bloat (700-word limit).
- **Automatic dependencies.** `code2b-tickets` scans the project's unfinished tickets and the batch itself. Every dependency becomes a "blocked by" relation and the Blocked status; if that fails, the primary lead is tagged in a comment, then messaged on Slack.
- **Ticket rewrite.** `rewrite <ID>` brings an existing ticket up to the standard in place, without deleting it. The creator, the assignee or a verified lead may rewrite it; only a verified lead may rewrite a ticket that already meets the standard.
- **Short Linear comments.** A "Linear comment format" section for CODING_STANDARDS: verdict first, one line per issue, at most 150 words for up to 5 issues, and one line for issues already reported. A project adopts it when a verified lead applies it through setup and `code2b-polish`.
- **Docs belong to the verified leads.** Only a verified lead changes ADRs, CODING_STANDARDS and GLOSSARY, and only through `code2b-polish`. A verified lead is a lead recorded in the project's CLAUDE.md (a project may record several; the first is the primary lead) or a Code2b company rule owner (the founders, listed once in [`company-rule-owners.md`](skills/code2b-setup-project/references/company-rule-owners.md)), verified as the user their own Linear or Slack connection in Claude Code is authenticated as (never a claude.ai connector). Recorded leads change only with a verified lead's approval. Nobody changes COMPANY_STANDARDS from the workflow.
- **Install by symlink.** Skills are symlinked, so a `git pull` updates every project.

## Skills

| Skill | Job |
| --- | --- |
| [`code2b-setup-project`](skills/code2b-setup-project/SKILL.md) | Project setup, including the 12 Project choices questions and the COMPANY_STANDARDS version check on every re-run; optional handoff to tickets ("Do you wish to create tickets from this session?") |
| [`code2b-tickets`](skills/code2b-tickets/SKILL.md) | Draft Technical, Research and update-skill tickets, check them against the project docs and open tickets, add their blocking dependencies, approve them; rewrite one existing ticket on request; split a ticket `code2b-ticket-review` hands over |
| [`code2b-ticket-review`](skills/code2b-ticket-review/SKILL.md) | Assess a ticket before implementation; hands its independent low/none tasks to `code2b-implement`, and starts a split when the developer chooses one |
| [`code2b-implement`](skills/code2b-implement/SKILL.md) | Implement an assessed ticket: independent low/none tasks alone, elevated and waiting tasks with the developer |
| [`code2b-code-review`](skills/code2b-code-review/SKILL.md) | Final review (ticket, release, polish); fixes naming findings automatically before the Spec axis; writes the description of the ticket's PR, asks PRBot to open it, waits for CodeRabbit and hands its findings on |
| [`code2b-hardener`](skills/code2b-hardener/SKILL.md) | Mutation testing inside the final review |
| [`code2b-visualize`](skills/code2b-visualize/SKILL.md) | Human-review page in VS Code |
| [`code2b-polish`](skills/code2b-polish/SKILL.md) | Verified-lead retrospective; the only path for changing ADRs, CODING_STANDARDS and GLOSSARY |
| [`code2b-report`](skills/code2b-report/SKILL.md) | Only path for logs and Linear/Slack writes; also changes a ticket's status and posts comments for the developer, and sends the message that asks PRBot for a PR |
| [`code2b-project-requirements`](skills/code2b-project-requirements/SKILL.md) | For clients, not developers: interviews the client in their own Claude and writes the project prompt they send to us |

Project logs:

| Folder (one file per entry) | Written by | Committed by |
| --- | --- | --- |
| `docs/history/code-changes/` | `code2b-report` | the Approve commit (`c2bviz event publish`), pushed |
| `docs/history/diff_mutations/` | `code2b-report` | `code2b-code-review` after a ticket review; a polish review's record waits for the next checkpoint or Approve commit |
| `docs/history/full_mutations/` | `code2b-report` | the next checkpoint or Approve commit |
| `docs/retrospective/doc-issues/` | `code2b-report` | `code2b-ticket-review` on the ticket's branch; otherwise the next checkpoint or Approve commit |
| `docs/retrospective/human-review-comments/` | `code2b-report` | the Approve commit (`c2bviz event publish`), pushed |

Linear comments the workflow writes follow the "Linear comment format" section of the project's `docs/CODING_STANDARDS.md`: the mention and verdict, one numbered item per issue (each with the reference the format asks for; a bare `file:line` does not count), the action last, at most 150 words for up to 5 issues, and one "Still unresolved" line for issues already reported. `code2b-setup-project` checks the section against its template; only a verified lead applies it, through `code2b-polish`. Until then, comments stay concise as before.

## Install

Symlink each skill into `~/.claude/skills/`. Do not copy them: a symlink keeps every project on the latest skills after a `git pull` of this repository.

```bash
mkdir -p ~/.claude/skills
for skill in "$PWD"/skills/code2b-* "$PWD"/skills/third_party_skills; do
  [ "$(basename "$skill")" = code2b-project-requirements ] && continue  # for clients
  ln -sfn "$skill" ~/.claude/skills/"$(basename "$skill")"
done
```

`third_party_skills` holds the user-invoked skills the code2b skills read from a fixed path next to them: `i-have-adhd`, and the Matt Pocock skills `to-tickets`, `wayfinder` and `retro` ([third_party_skills/README.md](skills/third_party_skills/README.md)).

Run it from the repository root. If `~/.claude/skills/<skill>` is an older copied folder, delete that folder first: `ln` does not replace a real directory.

### Connect Linear, Slack and CodeRabbit under your own account

The claude.ai Linear and Slack connectors belong to whoever owns the claude.ai login. Everything done through them is attributed to that person, and they never verify a lead. Add your own connections in Claude Code:

```bash
claude mcp add --scope user --transport http linear https://mcp.linear.app/mcp
claude mcp add --scope user --transport http slack https://mcp.slack.com/mcp --client-id 12389359179845.12921163128546 --client-secret --callback-port 3118
claude mcp add --transport http --scope user coderabbit https://mcp.coderabbit.ai/
```

- Ask Alex or Dusan for the Slack Client Secret, and type it only into the command's prompt. Never paste it into a chat.
- CodeRabbit is optional. Sign in with your own CodeRabbit account and choose **Read only**. Without it, you paste CodeRabbit's findings.
- Restart with `claude --continue`, then sign in through `/mcp`.
- Details, verification and the Slack app: [`mcp-connections.md`](skills/code2b-setup-project/references/mcp-connections.md).

Also install the [Matt Pocock skills](https://github.com/mattpocock/skills) plugin for the skills the code2b skills invoke: `grill-with-docs`, `tdd`, `pr`, `grilling`, `domain-modeling` and `writing-for-agents`. Then run `code2b-setup-project` in your repository; no ticket is implemented until setup is complete. The human-review page needs VS Code with its `code` CLI and Python 3. The PR description, and noticing the PR and the end of CodeRabbit's review, need the GitHub CLI `gh`, signed in (`gh auth login`); without it, the text is shown in chat and you tell the session when CodeRabbit has finished.

Keep Claude Code up to date (`claude update`, and the VS Code extension): the skills run on the alias `opus`, and an older Claude Code can start an older Opus.

## Send the requirements skill to a client

`code2b-project-requirements` is for clients, not for developers. Send the client two things: the ZIP file, and the text of [`CLIENT_INSTRUCTIONS.md`](skills/code2b-project-requirements/CLIENT_INSTRUCTIONS.md) as the message or as a document.

Make the ZIP from the repository root:

```bash
rm -f ~/code2b-project-requirements.zip
(cd skills && zip ~/code2b-project-requirements.zip code2b-project-requirements/SKILL.md)
```

It holds only `SKILL.md`. The client sends back one text with 11 numbered sections, in their own language; the numbers are the same in every language.

## Run the evals

Run a skill's eval suite with `scripts/run-evals.sh`, not `claude plugin eval skills/<skill>` directly. Many cases load sibling skills (`../../../code2b-report`), and the harness refuses plugin paths outside the plugin root. The script copies `skills/` to a temp folder and runs the suite from there.

```bash
scripts/run-evals.sh code2b-report                                  # whole suite
scripts/run-evals.sh code2b-report 'ticket-review-*'                # cases matching one glob
scripts/run-evals.sh code2b-tickets -- --runs 1 -j 4                # extra claude plugin eval options
```

- **Needs** `bubblewrap` and `socat` (`apt-get install -y bubblewrap socat`).
- **Defaults:** runs on Opus (`--model opus`; the skills refuse any other model), runs the case scaffolds, grants Bash, Write and Edit, and runs no no-plugin baseline.
- **Memory cap:** each run is capped at 6 GB through `systemd-run --user`, when available, so a runaway case ends that run instead of freezing the machine. Change it with `EVAL_MEM_MAX=8G`; `EVAL_MEM_MAX=off` disables it.
- **Results** go to `evals-results/<skill>/<timestamp>/` (`result.json`, `report.html`; ignored by git). `KEEP_WORK=1` keeps the run traces.
- **Writing graders:** an `llm` grader with `focus: trace` sees only the end of the main conversation, never a subagent's steps. Skills call each other through subagents, so check a sibling skill's work with `tool_used` (it counts subagent calls too), and its request with `tool: Agent`.

Company baseline: [COMPANY_STANDARDS.md](COMPANY_STANDARDS.md). No skill changes it in a project, not even for a verified lead. `code2b-setup-project` only imports it verbatim, and re-imports it when the project's copy has an older `Version:` line; a project records its own values as Project choices in CODING_STANDARDS.
