---
name: code2b-tickets
model: opus
effort: high
allowed-tools: Bash(printenv CLAUDE_EFFORT)
description: Turn a developer's request, or the confirmed conversation of a code2b-setup-project session, into approved Linear tickets for one Linear project, or rewrite one existing ticket on explicit request ("rewrite DEV-1023"). Owns discovery (Grilling, or Wayfinder for an unclear idea), Technical/Research/update-skill drafting, a docs gate checked by an independent subagent, a dependency scan of the project's unfinished tickets, the preview and the final confirmation; code2b-report then creates or rewrites the approved tickets. Use when the developer wants tickets written, planned, broken down or created ("make tickets for this", "turn this into Linear issues"), asks to rewrite a named ticket, when code2b-ticket-review hands over a ticket the developer chose to split, when code2b-setup-project hands off after "Do you wish to create tickets from this session?", or when code2b-polish hands over defects a new check exposed. Without readable docs/ only Research and update-skill tickets. Not for reviewing or blocking existing tickets (code2b-ticket-review); never starts ticket review or implementation.
---

# code2b-tickets

Turn a request or a confirmed conversation into **approved** Linear tickets, or rewrite one existing ticket. This skill owns discovery, clarification, drafting, the docs gate, the dependency scan, the preview, priority, assignee and the final confirmation. `code2b-report` owns every Linear write: it creates the approved tickets, rewrites an approved ticket and applies the blocking relationships.

The developer approves; the workflow executes exactly what was approved. Every step below protects that: nothing reaches Linear before the final "yes", and nothing reaches Linear except through `code2b-report`.

## Model and effort

This skill runs on Opus at effort `high` (shared contract item 14 in `code2b-setup-project`). At the start of every turn, before anything else:

1. Run `printenv CLAUDE_EFFORT`. When it is not `high`, or prints nothing, ask `### **Run /effort high. Is it set?**` and stop. After the answer, run the check again.
2. When the model you run on is not an Opus model, ask `### **Run /model opus. Is it set?**` and stop. After the answer, check again.

Do no other work while a check fails. No answer from the developer waives it.

- **Still wrong after the developer set it:** name the likely cause. The environment variable `CLAUDE_CODE_EFFORT_LEVEL` overrides both the skill and `/effort`; the developer unsets it and restarts the session.
- **Inside a subagent:** return the failed check to the caller, which asks the developer.
- Run exactly `printenv CLAUDE_EFFORT`, never `echo $CLAUDE_EFFORT`: the permission check refuses the variable expansion. Do not check or name an Opus version: the alias `opus` provides the newest one.

## Questions to the developer

Write every question, approval request or choice addressed to the developer as a bold level-3 Markdown heading on its own line, for example `### **Create these 3 tickets in Linear?**`; where headings do not render, use bold text alone. Keep the exact English wording and the order of the interaction. Never claim a larger font, and never use raw HTML or terminal escape sequences. Only developer-facing interaction is formatted this way: ticket titles and descriptions, the preview list and the `approval.question` in a request to `code2b-report` keep their normal formatting. (Shared contract item 9 in `code2b-setup-project`.)

## Entries

- **Setup handoff.** `code2b-setup-project` hands over the confirmed conversation context and project context after the developer answered yes to "Do you wish to create tickets from this session?". The interview already happened: reuse it. No mode selection and no type or area menus: split the handed-over conversation into tickets by category yourself (the first handoff after setup may cover everything the lead talked about), assign each ticket its type and areas, and grill only the tickets that still miss information (Step 3). Step 2 still comes first: the project question, alone.
- **Polish handoff.** `code2b-polish` hands over the concrete findings of a new check (file, symbol, rule, check output), the lead-confirmed context and the repository, after the lead chose tickets for them. The findings are the discovery: handle them like a setup handoff. The full flow applies from Step 2: project confirmation, docs gate, preview, priority, assignee and "Create these N tickets in Linear?". Starting preparation is not permission to create, and created tickets do not fix the defects. After the result (Step 11), return control to `code2b-polish` in the same reply: one line saying the polish run continues, after the links or the grouped outcome.
- **Standalone.** The developer invokes this skill, with or without an initial request, with or without a repository. Standalone never runs project setup, never invokes `domain-modeling`, and never creates `docs/` or any project document.
- **Rewrite.** The developer explicitly names an existing ticket to rewrite ("rewrite DEV-1023"). One ticket per invocation; several named tickets are processed one after another, each with its own approval. Follow [references/rewrite.md](references/rewrite.md). A rewrite starts only from the developer's explicit request: a `code2b-ticket-review` comment suggests it and never starts it.
- **Split handoff.** Accepted only from `code2b-ticket-review`, after the developer chose "split it" for a ticket with more than two `elevated` tasks. The handoff carries the ticket's identifier and full text, the per-task grades with evidence, the standards verdicts, the reason for the split, the repository path and the default project. Follow [references/split.md](references/split.md): the original ticket keeps the first part of the work, new tickets hold the rest. A split request from any other skill is refused; a developer who wants a split starts a rewrite or a standalone request.

## Mandatory write boundary

**Every Linear write is made by `code2b-report`, invoked as shared contract item 15 in `code2b-setup-project` describes.** This skill reads Linear (projects, teams, users, the team's statuses, the project's unfinished tickets, the ticket to rewrite) and makes no Linear write itself: no create, no update, no relationship, no comment, even when the Linear tool is right there and the payload is ready. The single boundary is what makes "tickets are created only after approval, only through `code2b-report`" checkable for the whole workflow.

**Calls to other code2b skills.** `code2b-report` and `code2b-polish` are called only through a foreground Agent call (general-purpose, `model: "opus"`, `effort: "medium"`). Its prompt says "caller: `code2b-tickets`", tells the subagent to load the skill with the Skill tool, and carries the complete request. Never load one of them with the Skill tool in this session: that lowers this skill's own effort level. When the subagent ends with `QUESTION FOR THE DEVELOPER`, show the question word for word, wait, and return the exact answer to the same subagent with SendMessage. When this skill itself runs in a subagent (split, setup or polish handoff), it ends with `QUESTION FOR THE DEVELOPER` for each of its own questions, with the options and the full preview, and it never calls `code2b-polish` itself: it ends with a `CALL REQUEST` for it.

This skill writes no repository file either: documentation issues go through `code2b-report`, rule changes through `code2b-polish` (Step 6). It commits nothing: a `doc-issues/` entry file it requested stays uncommitted. Say so, and that the next checkpoint on a ticket's branch or an Approve commit carries it.

## Boundaries

- **English output.** Every question, choice, preview, ticket title and description, confirmation request, error and completion line is English. The developer may write in another language: keep its meaning in the English ticket, and ask when a translation could change a consequential meaning.
- **One project per batch.** Every ticket in the batch goes to the single confirmed project. There is no per-ticket project.
- **update-skill tickets go to `code2b-agent-skills`, always.** They form their own batch (one or several update-skill tickets): Step 2 does not ask for their project, only confirms `code2b-agent-skills` through Linear MCP, and the dependency scan reads that project's unfinished tickets. When a session yields update-skill tickets next to Technical or Research tickets, the two batches run Steps 6–11 one after the other, each with its own preview, priority, assignee and "Create these N tickets in Linear?".
- **Dependency scan, never a duplicate scan.** Once the developer confirmed the project (Step 2), read the title and description of every unfinished ticket of that project: every state that is neither completed nor canceled (Backlog, Todo, In Progress, In Review, Blocked and the like), following pagination to the last page; filter by state in the query when the connector supports it. Use them only to find dependencies (Step 6). Never look for duplicates or overlap, never comment on what you read, and never scan another project. This overrides any connector guidance to check for matching issues before creating one. Read any other existing ticket only when the developer supplies it as context.
- **Project docs are read-only.** Never edit an ADR, `CODING_STANDARDS.md`, `COMPANY_STANDARDS.md` or `GLOSSARY.md`. Only a verified lead (a recorded lead or a Code2b company rule owner) changes ADRs, CODING_STANDARDS and GLOSSARY, and only through `code2b-polish`; nobody in the workflow changes COMPANY_STANDARDS (shared contract item 10 in `code2b-setup-project`).
- **Type and areas are not labels.** No Linear labels for the type (Technical, Research, update-skill) or the areas, no `ready-for-agent`, no type prefix in titles. The type is the description's first heading.
- **No parent/sub-issue links, no local ticket or spec files, no `to-spec` deliverable.**
- **Finished means created.** After creation, the job is done: no ticket review, no implementation, no follow-up offer.

## Step 0: Required skills

Check these before any other step, and use the names they are registered under:

| Skill | Needed for | How it is used |
| --- | --- | --- |
| `i-have-adhd` | every ticket title and description | user-invoked (`disable-model-invocation: true`): read its installed `SKILL.md` |
| `mattpocock-skills` `to-tickets` | breakdown, slicing, sequencing, blocking edges | user-invoked: read its installed `SKILL.md`; apply its planning principles here |
| `mattpocock-skills:grilling` | clarification | model-invocable: call it with the Skill tool |
| `mattpocock-skills` `wayfinder` | only when Wayfinder is chosen | user-invoked: read its installed `SKILL.md` when chosen |

**Finding an installed skill file.** User-invoked skills (`i-have-adhd`, `to-tickets`, `wayfinder`, `retro`) ship with the code2b skills, in the `third_party_skills` folder next to them. Read `<the folder that holds this skill's base directory>/third_party_skills/skills/<name>/SKILL.md` with the Read tool: for a base directory `.../skills/code2b-tickets`, that is `.../skills/third_party_skills/skills/i-have-adhd/SKILL.md`. They never appear in your skill list; that proves nothing. Search nowhere else. If that read fails, the skill is missing, unless the developer ran its slash command in this session. Read them read-only; when one was read and applied, say "applied from its installed instructions", never "invoked". Never modify, copy or rewrite a third-party skill to make it invocable.

**Read is not invoked.** When a skill was read and applied, say so ("applied from its installed instructions"); never claim it was invoked.

**`i-have-adhd` missing.** Ticket drafting does not start. Do not imitate its style as a substitute. While a required skill is missing, run no other step: no repository or project question and no Linear read. Say what is missing and stop.

1. Tell the developer it is missing and that ticket writing requires it.
2. Say that the code2b installation is incomplete: `third_party_skills` ships with the code2b skills, and the developer re-runs the install step of the code2b README.
3. Verify: read `third_party_skills/skills/i-have-adhd/SKILL.md` again.
4. If installation fails, or needs authentication, network access or permissions this session lacks, state the exact blocker and stop drafting until it is resolved.

**Another required skill missing** (`to-tickets`, `grilling`, or `wayfinder` once chosen): name it and explain what depends on it. For `to-tickets` and `wayfinder`, the code2b installation is incomplete (as above); for `grilling`, offer to install the `mattpocock-skills` plugin after approval, or the developer does. Do not replace it with an improvised interview or planning method.

## Step 1: Repository context

Setup and polish handoffs: the repository and project documents come with the handoff.

Standalone:

1. Inspect the session's working directory with `ls` (and `package.json`, `README` or `src/` when present) before stating anything about it. It is a repository when it holds project files: source code, a package manifest, a README or `.git`. A folder that holds only test tooling (for example `linear-mock/`) is not, and the directories you read skills from are never the project repository. If it is a repository, use it and name it. Otherwise ask: "Where is the repository located?" and wait for the answer before Step 2: the repository may hold the default project. The developer may answer that none is available.
2. Read what exists and is relevant: `CLAUDE.md` (its "Code2b workflow" section holds one `Lead developer:` and `Lead identity:` pair per lead; the first is the primary lead), `docs/CODING_STANDARDS.md` (its "Integrations" section holds the default Linear project), `docs/COMPANY_STANDARDS.md`, the glossary, relevant ADRs, READMEs and code in the affected area. Read-only.
3. Missing documents are fine for discovery. Do not create them and do not suggest running setup as a precondition.

**Without readable project docs** (no repository, or no readable `docs/`), only Research and update-skill tickets may be created: refuse every Technical ticket, say that the docs gate (Step 6) cannot run without the project documents, and offer a Research ticket for the work instead. An update-skill ticket never needs `docs/` (Step 4).

Without code, state what is unknown. Never invent architecture, paths, existing behavior or context-size estimates.

## Step 2: Linear project and team

Resolve and confirm the single project before anything else, in every entry except a rewrite and a split handoff (the ticket's own project applies), the setup and polish handoffs included. A project named in a handoff or in CODING_STANDARDS is only the default to offer. Ask the project question as the only question of that reply, then wait. Until the developer answers, read no tickets, draft nothing, and ask nothing else. The project is confirmed when the developer has answered and Linear MCP has resolved it. Nothing proceeds without a verified, accessible project.

1. **Inspect the Linear MCP capabilities** actually present in this session (tool names and parameters). If Linear MCP is unavailable, say so and stop: the batch has no verifiable destination.
2. **Configured default.** `docs/CODING_STANDARDS.md` ("Integrations") is the only source of the default project. If `CLAUDE.md` names a different project, disclose the discrepancy and use CODING_STANDARDS; do not edit either file.
3. **Ask.** List the accessible projects through Linear MCP.
   - With a default: offer it first, with the other accessible projects in parentheses as alternatives. Example: "Use **Orders Service** for these tickets? (Other projects: Billing, Mobile App)"
   - Without a default: ask the developer to choose from the accessible projects.
4. **Confirm the choice through Linear MCP** (fetch the project by ID or exact name). The confirmed project has a name, a stable ID and a URL.
5. **Same name twice.** Show distinguishing metadata (teams, lead, status, URL) and require an explicit choice.
6. **Not found.** Tell the developer to open **Projects** on the Linear website and give the exact project name. Do not proceed until the project resolves and is accessible.
7. **No access.** If the project exists but this connection cannot read or write it, say that precisely: a correct name does not fix missing permissions. Do not proceed.
8. **Team.** Take the team from the confirmed project (its teams) or the CODING_STANDARDS record. Exactly one valid team: use it without asking. Several: ask. Never guess.

Never resolve the project by scanning tickets. The standalone flow never writes the chosen project into CODING_STANDARDS or any other file.

## Step 3: Discovery

**Setup or polish handoff:** no mode choice and no type or area menus. Once the project is confirmed, split the handed-over context into tickets by category, assign each its type and areas (Step 4), and run the grilling rules below only for tickets that miss information.

**Standalone with a concrete request** (it names an outcome to build or a question to answer):

1. Present one choice: "Proceed with this request with Grilling". Do not offer Wayfinder.
2. Ask the type and area menus below, then grill.

**Standalone without a request:**

1. Ask: "What do you have on your mind?"
2. Offer two modes:
   - **Wayfinder**: explores a direction when the idea is not clear yet.
   - **Grilling**: clarifies technical disagreements and open questions when the nature of the project is already understood.
3. **Grilling**: the type and area menus, then grilling.
4. **Wayfinder**: read the installed `wayfinder` instructions and apply their charting in this conversation, calling `mattpocock-skills:grilling` for the conversation: name the destination, map the frontier breadth-first, keep unclear areas as fog, rule out-of-scope work out. The Code2B contract replaces its tracker steps: no map issue, no child tickets, no `wayfinder:` labels, no assignment claims, no research branches, no `domain-modeling` in standalone. Its decision questions become candidate Research tickets in Step 4, or `### Decisions` questions of an update-skill candidate; assign type and areas to the candidate tickets yourself, as in a handoff.

A vague initial request that names no concrete outcome is treated like "without a request": skip question 1 and offer the two modes.

### Type and area menus (standalone Grilling)

First ask:

```
### **Which ticket type?**
1. Technical
2. Research
3. update-skill
```

update-skill asks no area menu: go straight to grilling. For Technical, then ask, and say that one request may touch several areas:

```
### **Which area?** (choose one or more, e.g. "1, 3", or "all")
1. Backend -> endpoints, middleware, API security, validation, errors, configuration
2. Frontend -> screens, components, UI states, API calls
3. Data -> schema, migrations, rollback, backfill, existing data
4. Integration -> external systems, credentials location, configuration steps, verification
5. AI/ML -> LLM prompts and tools, models (hosted, local, Hugging Face), training and fine-tuning, inference, datasets, evaluation, cost and latency
```

The answers describe the request. When it becomes several tickets, each ticket gets its own subset of the chosen areas (Step 5).

### Grilling rules

Always call `mattpocock-skills:grilling` (Skill tool), even when the request looks complete, with the request, the repository context, the type and areas, and these rules:

- **Areas steer; they are not a checklist.** Ask only about fields the change actually affects. Renaming `/v1/parse` to `/app/parse` opens no question about handlers, middleware or validation.
- **Facts from code, decisions from the developer.** Look up existing behavior, names, paths and signatures in the code yourself; ask the developer only for decisions. Give a recommended answer with each question.
- **Only questions that change a ticket.** If nothing needs clarification, say so and go straight to drafting: the preview (Step 7) is where the developer reviews the scope, so a scope summary needs no confirmation question. Do not manufacture questions.
- **Unfinished tickets fill gaps.** Run the dependency scan (Boundaries) before grilling and give its tickets to grilling as context. Something an unfinished ticket of the project creates is not missing information and not a new ticket: it is a dependency (Step 6).
- **Missing information keeps grilling going.** When the developer wants to stop while information is missing, say that grilling continues and name what is missing and why the ticket needs it, then ask the next question.
- **update-skill: scope check first.** Before the first question about an update-skill ticket, apply [references/update-skill-scope.md](references/update-skill-scope.md) to yourself, in Grilling and Wayfinder alike, and again whenever an answer changes the scope. Every dependent it finds goes into the ticket's Impact map automatically.
- **update-skill: keep every answer.** Grilling covers the update-skill design fields the change affects ([references/ticket-format.md](references/ticket-format.md)). Record every question asked and the developer's answer, in order, and every alternative the developer rejected with its reason: they become the ticket's `### Decisions` section. Look up file paths, sections and existing wording in the skills repository yourself.
- **Done** when an implementer, agent or human, could start the ticket without a single question back. For update-skill: when a plain frontier model could implement and evaluate it from the ticket alone.

A rule conflict you notice while grilling is raised then; the docs gate in Step 6 still runs on the drafts.

## Step 4: Ticket nature

Every ticket is **Technical**, **Research** or **update-skill**.

- **Research** answers a question. It states the question, the investigation boundaries, and a verifiable expected output (for example a comparison and a reasoned recommendation). It requires no implementation and does not presume its conclusion. A Research ticket that questions or evaluates a rule is allowed; it does not violate the rule.
- **Technical** builds confirmed behavior. It states the intended behavior, the technical design for its areas, a clear scope, and verifiable acceptance criteria. Its areas are one or more of Backend, Frontend, Data, Integration, AI/ML.
- **update-skill** changes the code2b skills themselves (the `code2b-skills` repository). Every ticket that improves a code2b skill is update-skill, in every entry: standalone, setup handoff, polish handoff and rewrite. It is a type of its own, with no areas, and is never combined with Technical or Research. It needs no `docs/`. A plain frontier model implements it outside the code2b workflow (no `code2b-ticket-review`, no `code2b-implement`, no `code2b-code-review`), so the ticket holds every decision and every technical detail that model needs.

**Open decision.** Ask explicitly: "Do you want a Research ticket for this, or further discussion now to make it a Technical ticket?" (for a change to the code2b skills: "...to make it an update-skill ticket?"). Do not choose silently.

**The one silent default.** When repository information is unavailable and the work cannot be clarified enough for a Technical ticket, prepare a Research ticket for the uncertainty and say why.

**Rejected ideas stay out.** Alternatives the developer rejected or did not select are never turned into tasks. An update-skill ticket records them in its `### Decisions` section as "Rejected: X, because Y"; they still never become tasks.

## Step 5: Draft the breakdown

Read the installed `to-tickets` instructions and apply its planning principles. This skill does the drafting; `to-tickets` is not invoked and its publishing step does not run.

- **Vertical slices.** Each Technical ticket is a narrow, complete, verifiable slice. Prefactoring comes first.
- **Expand–contract** for a wide mechanical refactor that no vertical slice can land green: expand, migrate in batches, contract.
- **Sequencing and blocking edges.** Order tickets so blockers come first.
- **Granularity review.** The developer judges whether tickets should merge or split.

**Areas per ticket.** Each Technical ticket gets the subset of areas it actually touches; its `### Technical design` section covers only those (format in [references/ticket-format.md](references/ticket-format.md)). An update-skill ticket has no areas; its `### Design` section holds only the update-skill fields the change affects.

**Size.** Plan each ticket so a frontier model can complete it within a fresh working context of fewer than 150,000 tokens, counting instructions, relevant code and documents, conversation, tool output and room for its own work. This is a planning judgment, not a measured fact; without code access, say the estimate is unverified. A Technical description has a hard limit of 700 words; Research has none. When work is too large, or a description passes the limit, propose smaller meaningful tickets and get the developer's approval of the split. **update-skill has neither rule:** no word limit, no context-size estimate, never split for size.

**Dependencies within the batch.** A ticket that needs something another ticket of this batch builds or decides is blocked by it. Add each such dependency yourself, like a dependency-scan dependency (Step 6): no confirmation question, shown with its reason in the preview (Step 7), removable only when the developer states a reason (when they ask without one, ask for it).

An update-skill ticket blocked by another ticket of this batch also says so in its `### Context`: `Blocked by "<title of the blocking ticket>" (same batch): <reason>`.

**Never guess a Research result** to fill in a dependent Technical ticket. Either defer that Technical ticket until the research is done, or limit it to what is already confirmed; ask which.

**Writing.** Load the `i-have-adhd` rules (Step 0), then write every title and description in English following them, applied to a ticket: the outcome first, one bounded statement per bullet, numbered steps for procedures, concrete values, no preamble, recap, filler or idioms. Its list cap shapes presentation only: group items under headings; never drop scope or a criterion. Use the description format in [references/ticket-format.md](references/ticket-format.md).

## Step 6: Docs gate and dependency scan

Every draft passes this gate before it first appears in the preview, and again whenever its content changes afterward (an edit, a merge, a split, a rule changed by `code2b-polish`). A Technical ticket that conflicts with a rule is never created: there is no "create anyway".

1. **Scan.** Use the project's unfinished tickets, read once the project was confirmed and before grilling (Boundaries, "Dependency scan").
2. **Check with an independent subagent.** Start one fresh subagent (Agent tool, `model: "opus"`, `effort: "high"`). Its prompt is the full text of [references/docs-gate.md](references/docs-gate.md), followed by the complete drafts (title, type, areas, description), the repository path, and the scanned tickets (identifier, title, description, state). Give it nothing from the conversation: it judges the drafts against `docs/` only. It returns, per draft, the rule conflicts (direct and through consequences) and the dependencies on scanned tickets.
3. **Verify its output.** Every conflict quotes a rule that exists in the named document, and every dependency names a scanned ticket. Re-run the check when a finding fails this; never drop a valid finding because you see it differently.
4. **Conflicts:** handle each one as [references/rule-conflicts.md](references/rule-conflicts.md) describes: show it, check whether the developer is a verified lead, and offer option A (change the ticket) and option B (change the rule: a verified lead through `code2b-polish`, anyone else through an Urgent Research ticket for the primary lead). A COMPANY_STANDARDS conflict has only option A. A conflict with a "Project choices" answer counts as a CODING_STANDARDS conflict: the gate cites the answer (for example the Q8 answer), and both options apply. Then continue with the changed or remaining drafts.
5. **update-skill drafts:** the subagent checks no rule conflicts for them (they have no `docs/` and change the skills, not a project); it only finds their dependencies on the scanned tickets. Each such dependency is also written into the draft's `### Context` as `Blocked by <identifier>: <reason>`, because the plain model that implements the ticket works outside the workflow.
6. **Dependencies:** each found dependency becomes a "blocked by" relationship automatically, without a confirmation question. Show it in the preview (Step 7). The developer may remove one only by stating a reason; when they ask to remove one without a reason, ask for it.

## Step 7: Preview and breakdown review

Show the preview:

```
5 tickets for Orders Service

⚠️ Check each ticket's type and areas. The agent assigned them; you are responsible for correcting any that are wrong.

1. Export orders as CSV — Technical · Backend
   Adds a CSV download of the filtered order list for support staff.
2. Choose the PDF invoice library — Research
   Compares two libraries against our hosting limits and recommends one.
3. Decide how to protect the payment webhook — Research · Urgent · assigned to Dana Reviewer (lead)
   Asks the lead to resolve a conflict with ADR 0004 before the rate limit is built.
...

Dependencies
- 4 is blocked by 2: the invoice layout depends on the chosen library.
- 1 is blocked by ORD-41 (open): the export shows the `cancelled` status ORD-41 adds.
```

- Total count, the warning line exactly as shown, then one numbered entry per ticket: title, type with its areas (`Technical · Backend, Data`), `Research` or `update-skill`, and a one-sentence summary with just enough to understand the task and pick an assignee. No implementation detail: no routes, status codes, file or function names. Those belong in the description.
- A rule-conflict Research ticket shows its fixed priority and its assignee, the primary lead.
- Dependencies in plain words below the list: every "blocked by" within the batch and from the dependency scan (with the open ticket's identifier), each with its reason. They were added automatically; the developer may remove one only by stating a reason.
- The developer may see any full description on request ("show 3").

The developer may remove, edit, merge or split tickets and correct any type or area. A type corrected to update-skill passes the scope check first, and grilling resumes for its Decisions. A removed dependency also loses its `Blocked by` line in an update-skill Context. After each change, run the gate (Step 6) for the changed tickets, refresh the preview and ask only newly necessary questions; never restart the interview. Move on when the developer accepts the breakdown.

## Step 8: Priority

Ask for priority after the breakdown is accepted. Offer the priorities the Linear connector actually supports, including **No priority** (Linear: No priority, Urgent, High, Medium, Low).

- One answer applies to the whole batch by default; accept per-ticket exceptions ("High, but 4 is Low").
- An ambiguous phrase ("not urgent", "normal", "soon") gets a clarifying question with the candidate values. Never map it silently.
- A rule-conflict Research ticket stays Urgent and is not part of the question.

## Step 9: Assignee

Ask for the assignee after priority.

- Resolve names through Linear MCP among the users who can be assigned in the team.
- Ambiguous name: show distinguishing details (full name, display name, email) and ask.
- Offer **Leave unassigned**.
- One answer applies to the whole batch by default; accept per-ticket exceptions.
- Never assign anyone the developer did not choose. The single exception is a rule-conflict Research ticket: it goes to the primary lead and is not part of the question.

## Step 10: Final confirmation

Ask exactly: "Create these N tickets in Linear?" with N as the current count. Do not repeat the preview.

- The approval covers the current ticket content, types, priorities, assignees and every "blocked by" relationship in the preview.
- A material change after approval (content, count, project, priority, assignee, dependency) needs a new "Create these N tickets in Linear?".
- No answer, or anything other than a clear yes, creates nothing.

Initial status is not asked: the team's default initial status applies (`code2b-report` sets the team's Blocked status on every blocked ticket, when the team has one).

## Step 11: Creation through `code2b-report`

After a clear yes:

1. Build the ticket-creation request (format below). Read its schema first, `schemas/ticket-creation-request.schema.json` in the `code2b-report` skill directory, and match its field names exactly.
2. Call `code2b-report` ("Calls to other code2b skills") with the request JSON in the prompt. This call is the handoff: reading `code2b-report`'s files and running its steps yourself is not. One call carries one request: a second request (for example a rewrite after a creation) is a second, separate Agent call.
3. Let `code2b-report` run its action 7: it makes every create, relationship and status write.
4. Answer from its returned results (below).

If `code2b-report` is unavailable, show the prepared request, say nothing was created, and stop.

The request is the ticket-creation request that `code2b-report` validates (action `create-approved-tickets`, caller `code2b-tickets`): the confirmed project and team, every ticket's complete English title and description, its nature, priority and assignee (explicit "No priority" and "unassigned" included), the dependencies (each with its source: `batch` for another ticket of this batch, `dependency-scan` for an open ticket the scan found, `developer-supplied` for an existing ticket the developer supplied), the primary lead from CLAUDE.md (name and Linear user ID, when recorded) for the blocking fallback, and the approval (the question asked and the developer's verbatim answer). Use the preview numbering as the ticket order.

`code2b-report` returns a result per ticket, per relationship and per status change, and for every failed relationship or Blocked status the fallback it delivered: a comment tagging the primary lead on the blocked ticket, or a Slack message to the primary lead when the comment failed too.

**Full success** (every ticket confirmed created with the approved attributes, every relationship and Blocked status confirmed, and no write returned an error or an unconfirmed result, even when a later read found the ticket): your entire reply is the links to the created tickets, one per line, in preview order (a polish handoff adds its one return line). Nothing else: no intro line, no recap of attributes, statuses or relationships from `code2b-report`'s result, no offer, no next step.

**Anything else:**

1. State the problem in one line.
2. Group the outcome: **created** (confirmed, with links), **not created** (confirmed by evidence), **uncertain** (sent but unconfirmed), and **not attempted**. A ticket found after an unconfirmed write is listed under **created** with that evidence.
3. Report a failed or uncertain relationship or Blocked status separately from ticket creation: the tickets exist; the blocking link or status does not, or is unconfirmed. Also say whether the lead was told (comment or Slack) and quote what was sent.
4. Name the tickets and relationships the developer should retry. For uncertain ones, say what to check first.
5. Do not retry automatically, and never send the same write twice (`code2b-report`, "One call per write"). When the developer asks for a retry, send `code2b-report` only the remaining items, with the confirmed identifiers of created tickets, so nothing is created twice.

Keep the confirmed results in this conversation. No background service, polling loop or persistence file.
