# Code2B Agentic Workflow
Release version 0.0.3

Claude Code skills that take a project from setup to a reviewed PR. The skill files are authoritative.

## Unreleased

- **Change log written at Approve (DEV-1063).** The ticket's `docs/history/code-changes/` entry is no longer requested after the local final review. `code2b-code-review` requests it in the final human review, after Approve, and the Approve time is the entry's date. `event publish` then commits it together with the review comments and the ticket's other pending logs in one commit (the entry alone when there are no comments) and pushes it.
- **Docs field.** New entries have 10 fields: a `Docs` field lists the `docs/` paths the ticket added, modified or deleted. Old 9-field entries stay valid.
- **Replace while unmerged.** A later Approve replaces the ticket's entry while it is not on the default branch. A changed head (application files differ from the approved head) needs a new final review, CodeRabbit clearance and Approve. A rebase with an identical ticket diff does not.
- **References.** References confirmed on the review page are recorded with `c2bviz reference record`, not as `Correction of` entries. Old `Correction of` entries are still read; no new ones are written.
- **Manual report.** The manual `code-changes` report is a fallback only for an approved head without an entry.
- **update-skill tickets (DEV-1089).** `code2b-tickets` offers a third type, `update-skill`, for changes to the code2b skills themselves. A plain frontier model implements it outside the workflow, without a second grilling.
  - Always offered; needs no `docs/`. The docs gate checks no rules for it; the dependency scan still runs.
  - Always goes to the Linear project `code2b-agent-skills`, in a batch of its own.
  - Only Claude Opus 5.5 at effort high drafts or rewrites one.
  - A scope check maps the change's impact on every other skill, schema, eval and README into the ticket's Impact map automatically.
  - The ticket holds every grilling question and answer (`Decisions`), rejected alternatives as `Rejected: X, because Y`, repo-relative paths, the eval cases and a `How to run` section. No word limit, never split for size.
  - Evals run only for the skills the ticket changes.
- **Naming fixes before Spec (DEV-1087).** `code2b-code-review` now fixes naming findings automatically before the Spec axis.
  - **Rule.** The safety line is where a name lives, not its visibility. A name that exists only in this repository's code, and that the ticket introduced or whose declaration it changed, is renamed: also exported symbols, test names, mocks and re-exports, and files, modules and directories the ticket added. The coordinator picks a name that needs judgement. An identifier the ticket names is never renamed.
  - **Persisted names.** DB, migration, JSON, HTTP, env, config, enum, log and metric names get one batched question, never a silent rename. A no keeps them blocking.
  - **Order.** Standards first, then the naming cycle, then the Standards re-check and Spec in parallel. Before hardening, Spec runs once, on the renamed content.
  - **Two cycles.** A second cycle fixes only findings the re-check reports for the first time; then only Standards runs again.
  - **Reports.** The notice and the final report show a rename table (Kind · File · Old name · New name). Pre-existing names the ticket did not touch go to a non-blocking "Pre-existing naming" list. The change-log entry is unchanged.
  - **Commit subjects.** Every checkpoint gets its own imperative subject, and the final amendment keeps it. Git-rule findings on pushed or foreign commits are non-blocking "Git notes".
  - `code2b-implement` takes up to two naming tasks per review, skips a bad row instead of stopping the task, and writes one Low-risk item per task.
- **Logs are committed (DEV-1077, DEV-1088).** Every log reaches the default branch with its ticket's PR. The workflow still pushes only the Approve commit.
  - **Who commits.** The skill that requested a write makes one log-only commit on the ticket's branch with `logtool.py commit-logs`: `code2b-code-review` its mutation-history record, `code2b-ticket-review` its documentation issues. On the default branch or another ticket's branch, nothing is committed and the developer is told. `code2b-report` never commits.
  - **The checkpoint stages `docs/`.** The ticket's own document changes and the new entry files of this ticket (or of no ticket) join the checkpoint. A document missing from the handoff, a rule document, another ticket's entry file or an edited or deleted entry file is asked about first. Handoff files, `.code2b/`, the two Approve logs and COMPANY_STANDARDS never join it.
  - **The Approve commit sweeps.** `event publish` also commits new entry files of this ticket, or of no ticket, in `doc-issues/` and the mutation-history folders, and names what it leaves out.
  - **Logs are records.** No file under `docs/history/` or `docs/retrospective/` is drift, on the review page or in the axes' diff.
  - **Setup.** CodeRabbit path filters for the two log directories are an optional check.
- **One file per log entry.** The five project logs are folders; each entry is its own file named `<YYYYMMDD-HHMM>-<ticket>-<person>.md`. Merges, including GitHub squash merges, never conflict on new entries, and polish removals stay removed. Setup splits existing log files once, with approval, and removes the old `merge=union` lines.
- **Project choices (DEV-1076, draft for the rule owners).** COMPANY_STANDARDS keeps every rule about how to write code. Each rule that fixes a project-dependent value (tool, version, path, layout, enum casing under an external contract, HTTP prefix, DB naming, migrations, frontend stack) is marked *Default (project choice Qn)*.
  - **12 setup questions.** `code2b-setup-project` asks Q1 to Q12 ([`project-choices.md`](skills/code2b-setup-project/references/project-choices.md)) and records the answers in a "Project choices" section of `docs/CODING_STANDARDS.md`. Each default is the previous company value, so answering `default` loses no rule. For existing code, setup proposes each answer from the code first.
  - **Who writes the answers.** Setup writes missing answers with the developer's approval. Changing an existing answer is a CODING_STANDARDS change by a verified lead through `code2b-polish`.
  - **Readers.** A Project choices answer is a project rule: ticket review Stage 1, the `code2b-tickets` docs gate and the Standards axis check against it. The required checks of `code2b-code-review` come from the Q3 answer first, then the company default commands.
  - **Scope rule.** Company and project rules apply to new and changed code; existing code is brought in line when a ticket touches it.
  - **Version check.** COMPANY_STANDARDS has a `Version:` line. A re-run of setup re-imports an outdated copy verbatim, then asks only the questions not answered yet. Rules made redundant by an answer or the scope rule go to `code2b-polish` as a documentation issue.
  - **Company destinations.** The `skill-issues` Slack channel is defined in a "Company destinations" section of COMPANY_STANDARDS.
  - **Also changed.** Branch names follow the Linear branch name (`<user>/dev-<n>-<slug>`). COMPANY_STANDARDS no longer claims mutation-testing defaults: profiles are per project.
- **Slack MCP is optional.** Setup requires only Linear MCP. Without Slack, a skill-issue report is returned for the developer to paste into the `agent-skills` channel.
- **One command for every eval case (DEV-1123).** `scripts/run-evals.sh <skill>` runs a skill's whole eval suite, including the cases that load sibling skills (see "Run the evals").
- **Ticket review asks before implementing.** For a low/none-only ticket, `code2b-ticket-review` no longer invokes `code2b-implement` automatically. It asks whether to invoke it now or to first explain the scope and the changes it will make. PR findings mode asks the same once for all low/none finding fixes.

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
- **Docs belong to the verified leads.** Only a verified lead changes ADRs, CODING_STANDARDS and GLOSSARY, and only through `code2b-polish`. A verified lead is a lead recorded in the project's CLAUDE.md (a project may record several; the first is the primary lead) or a Code2b company rule owner (the founders, listed once in [`company-rule-owners.md`](skills/code2b-setup-project/references/company-rule-owners.md)), verified as the user the Linear or Slack connector is authenticated as. Recorded leads change only with a verified lead's approval. Nobody changes COMPANY_STANDARDS from the workflow.
- **Install by symlink.** Skills are symlinked, so a `git pull` updates every project.

## Skills

| Skill | Job |
| --- | --- |
| [`code2b-setup-project`](skills/code2b-setup-project/SKILL.md) | Project setup, including the 12 Project choices questions and the COMPANY_STANDARDS version check on every re-run; optional handoff to tickets ("Do you wish to create tickets from this session?") |
| [`code2b-tickets`](skills/code2b-tickets/SKILL.md) | Draft Technical, Research and update-skill tickets, check them against the project docs and open tickets, add their blocking dependencies, approve them; rewrite one existing ticket on request |
| [`code2b-ticket-review`](skills/code2b-ticket-review/SKILL.md) | Assess a ticket before implementation |
| [`code2b-implement`](skills/code2b-implement/SKILL.md) | Implement an assessed ticket |
| [`code2b-code-review`](skills/code2b-code-review/SKILL.md) | Final review (ticket, release, polish); fixes naming findings automatically before the Spec axis |
| [`code2b-hardener`](skills/code2b-hardener/SKILL.md) | Mutation testing inside the final review |
| [`code2b-visualize`](skills/code2b-visualize/SKILL.md) | Human-review page in VS Code |
| [`code2b-polish`](skills/code2b-polish/SKILL.md) | Verified-lead retrospective; the only path for changing ADRs, CODING_STANDARDS and GLOSSARY |
| [`code2b-report`](skills/code2b-report/SKILL.md) | Only path for logs and Linear/Slack writes |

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
  ln -sfn "$skill" ~/.claude/skills/"$(basename "$skill")"
done
```

`third_party_skills` holds the user-invoked skills the code2b skills read from a fixed path next to them: `i-have-adhd`, and the Matt Pocock skills `to-tickets`, `wayfinder` and `retro` ([third_party_skills/README.md](skills/third_party_skills/README.md)).

Run it from the repository root. If `~/.claude/skills/<skill>` is an older copied folder, delete that folder first: `ln` does not replace a real directory.

Also install the [Matt Pocock skills](https://github.com/mattpocock/skills) plugin for the skills the code2b skills invoke: `grill-with-docs`, `tdd`, `pr`, `grilling`, `domain-modeling` and `writing-for-agents`. Then run `code2b-setup-project` in your repository; no ticket is implemented until setup is complete. The human-review page needs VS Code with its `code` CLI and Python 3.

## Run the evals

Run a skill's eval suite with `scripts/run-evals.sh`, not `claude plugin eval skills/<skill>` directly. Many cases load sibling skills (`../../../code2b-report`), and the harness refuses plugin paths outside the plugin root. The script copies `skills/` to a temp folder and runs the suite from there.

```bash
scripts/run-evals.sh code2b-report                                  # whole suite
scripts/run-evals.sh code2b-report 'ticket-review-*'                # cases matching one glob
scripts/run-evals.sh code2b-tickets -- --runs 1 --model sonnet -j 4 # extra claude plugin eval options
```

- **Needs** `bubblewrap` and `socat` (`apt-get install -y bubblewrap socat`).
- **Defaults:** runs the case scaffolds, grants Bash, Write and Edit, and runs no no-plugin baseline.
- **Memory cap:** each run is capped at 6 GB through `systemd-run --user`, when available, so a runaway case ends that run instead of freezing the machine. Change it with `EVAL_MEM_MAX=8G`; `EVAL_MEM_MAX=off` disables it.
- **Results** go to `evals-results/<skill>/<timestamp>/` (`result.json`, `report.html`; ignored by git). `KEEP_WORK=1` keeps the run traces.

Company baseline: [COMPANY_STANDARDS.md](COMPANY_STANDARDS.md). No skill changes it in a project, not even for a verified lead. `code2b-setup-project` only imports it verbatim, and re-imports it when the project's copy has an older `Version:` line; a project records its own values as Project choices in CODING_STANDARDS.
