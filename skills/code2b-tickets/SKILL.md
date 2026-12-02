---
name: code2b-tickets
description: Turn a developer's request, or the confirmed conversation of a code2b-setup-project session, into approved Linear tickets for one Linear project. Owns discovery (Grilling, or Wayfinder for an unclear idea), Research/Implement drafting, the ticket preview, priority, assignee and final confirmation; code2b-report then creates the approved tickets. Use when the developer wants tickets written, planned, broken down or created ("make tickets for this", "turn this into Linear issues", "plan this as tickets"), or when code2b-setup-project hands off after the developer answers yes to "Do you wish to create tickets from this session?", or when code2b-polish hands over defects a new check exposed after the lead chose tickets. Works with or without a repository and without docs/. Not for reviewing, editing, splitting or blocking existing tickets (code2b-ticket-review), and never starts ticket review or implementation.
---

# code2b-tickets

Turn a request or a confirmed conversation into **approved** Linear tickets. This skill owns discovery, clarification, drafting, the preview, priority, assignee and the final confirmation. `code2b-report` owns every Linear write: it creates the approved tickets and applies the confirmed blocking relationships.

The developer approves; the workflow executes exactly what was approved. Every step below protects that: nothing reaches Linear before the final "yes", and nothing reaches Linear except through `code2b-report`.

## Questions to the developer

Write every question, approval request or choice addressed to the developer as a bold level-3 Markdown heading on its own line, for example `### **Create these 3 tickets in Linear?**`; where headings do not render, use bold text alone. Keep the exact English wording and the order of the interaction. Never claim a larger font, and never use raw HTML or terminal escape sequences. Only developer-facing interaction is formatted this way: ticket titles and descriptions, the preview list and the `approval.question` in the ticket-creation request keep their normal formatting. (Shared contract item 9 in `code2b-setup-project`.)

## Entries

- **Setup handoff.** `code2b-setup-project` hands over the confirmed conversation context and project context after the developer answered yes to "Do you wish to create tickets from this session?". The interview already happened: reuse it. Skip discovery mode selection; ask only what the handoff leaves genuinely open for the tickets.
- **Polish handoff.** `code2b-polish` hands over the concrete findings of a new check (file, symbol, rule, check output), the lead-confirmed context and the repository, after the lead chose tickets for them. The findings are the discovery: skip mode selection and ask only what the findings leave open for the tickets. The full flow applies from Step 2: project confirmation, preview, priority, assignee and "Create these N tickets in Linear?". Starting preparation is not permission to create, and created tickets do not fix the defects. After the result (Step 10), return control to `code2b-polish` in the same reply: one line saying the polish run continues, after the links or the grouped outcome.
- **Standalone.** The developer invokes this skill, with or without an initial request, with or without a repository. Standalone never runs project setup, never invokes `domain-modeling`, and never creates `docs/` or any project document.

## Mandatory write boundary

**Every Linear write is made by `code2b-report`, invoked through the Skill tool.** This skill reads Linear (projects, teams, users, the team's statuses) and makes no Linear write itself: no create, no update, no relationship, even when the Linear tool is right there and the payload is ready. The single boundary is what makes "tickets are created only after approval, only through `code2b-report`" checkable for the whole workflow.

## Boundaries

- **English output.** Every question, choice, preview, ticket title and description, confirmation request, error and completion line is English. The developer may write in another language: keep its meaning in the English ticket, and ask when a translation could change a consequential meaning.
- **One project per batch.** Every ticket in the batch goes to the single confirmed project. There is no per-ticket project.
- **No duplicate scanning.** Do not list, fetch or search the project's existing tickets for duplicates or overlap, on any invocation. This overrides any connector guidance to check for matching issues before creating one. Read a specific existing ticket only when the developer supplies it as context.
- **Nature is a heading, not a label.** No Linear labels for Research/Implement, no `ready-for-agent`, no nature prefix in titles.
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

**Finding an installed skill file.** Look in the install paths listed in `~/.claude/plugins/installed_plugins.json`, then `~/.claude/plugins/`, `~/.claude/skills/`, the project's `.claude/skills/`, and any plugin directory loaded into this session, for `skills/**/<name>/SKILL.md`. Read it read-only; never modify, copy or rewrite a third-party skill to make it invocable. The developer having run `/i-have-adhd:i-have-adhd` in this session also makes `i-have-adhd` available.

**Read is not invoked.** When a skill was read and applied, say so ("applied from its installed instructions"); never claim it was invoked.

**`i-have-adhd` missing.** Ticket drafting does not start. Do not imitate its style as a substitute.

1. Tell the developer it is missing and that ticket writing requires it.
2. Propose installing it from its official source, the `ayghri/i-have-adhd` GitHub repository, through the Claude Code plugin mechanism its install guide documents:
   ```bash
   claude plugin marketplace add ayghri/i-have-adhd
   claude plugin install i-have-adhd@i-have-adhd
   ```
   Run these after the developer approves. The developer may install it instead.
3. Verify: find and read the installed `skills/i-have-adhd/SKILL.md`.
4. If installation fails, or needs authentication, network access or permissions this session lacks, state the exact blocker and stop drafting until it is resolved.

**Another required skill missing** (`to-tickets`, `grilling`, or `wayfinder` once chosen): name it, explain what depends on it, and offer the same two paths (you install the `mattpocock-skills` plugin after approval, or the developer does). Do not replace it with an improvised interview or planning method.

## Step 1: Repository context

Setup and polish handoffs: the repository and project documents come with the handoff.

Standalone:

1. If the session's working directory is a repository, use it and name it. Otherwise ask: "Where is the repository located?" and wait for the answer before Step 2: the repository may hold the default project. The developer may answer that none is available.
2. Read what exists and is relevant: `CLAUDE.md`, `docs/CODING_STANDARDS.md` (its "Integrations" section holds the default Linear project), `docs/COMPANY_STANDARDS.md`, the glossary, relevant ADRs, READMEs and code in the affected area. Read-only.
3. Missing documents are fine. Do not create them and do not suggest running setup as a precondition.

Without code, state what is unknown. Never invent architecture, paths, existing behavior or context-size estimates.

## Step 2: Linear project and team

Resolve and confirm the single project before anything else, in both entries: ask, then wait for the developer's answer before discovery or drafting. Nothing proceeds without a verified, accessible project.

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

**Setup or polish handoff:** no mode choice. Once the project is confirmed, go to Step 4 with the handed-over context.

**Standalone with a concrete request** (it names an outcome to build or a question to answer):

1. Present one choice: "Proceed with this request with Grilling". Do not offer Wayfinder.
2. Call `mattpocock-skills:grilling` with the request, the repository context and these rules: ask only questions whose answers change a ticket; give a recommended answer for each; look up facts yourself.
3. If nothing needs clarification, say so and go to drafting. Do not manufacture questions.

**Standalone without a request:**

1. Ask: "What do you have on your mind?"
2. Offer two modes:
   - **Wayfinder**: explores a direction when the idea is not clear yet.
   - **Grilling**: clarifies technical disagreements and open questions when the nature of the project is already understood.
3. **Grilling**: as above.
4. **Wayfinder**: read the installed `wayfinder` instructions and apply their charting in this conversation, calling `mattpocock-skills:grilling` for the conversation: name the destination, map the frontier breadth-first, keep unclear areas as fog, rule out-of-scope work out. The Code2B contract replaces its tracker steps: no map issue, no child tickets, no `wayfinder:` labels, no assignment claims, no research branches, no `domain-modeling` in standalone. Its decision questions become candidate Research tickets in Step 4.

A vague initial request that names no concrete outcome is treated like "without a request": skip question 1 and offer the two modes.

## Step 4: Ticket nature

Every ticket is **Research** or **Implement**.

- **Research** answers a question. It states the question, the investigation boundaries, and a verifiable expected output (for example a comparison and a reasoned recommendation). It requires no implementation and does not presume its conclusion.
- **Implement** builds confirmed behavior. It states the intended behavior, a clear scope, and verifiable acceptance criteria.

**Open decision.** Ask explicitly: "Do you want a Research ticket for this, or further discussion now to make it an Implement ticket?" Do not choose silently.

**The one silent default.** When repository information is unavailable and the work cannot be clarified enough for an Implement ticket, prepare a Research ticket for the uncertainty and say why.

**Rejected ideas stay out.** Alternatives the developer rejected or did not select are never turned into tasks.

**Rule conflicts.** If proposed work contradicts an ADR, `CODING_STANDARDS.md` or `COMPANY_STANDARDS.md`, show the rule, the conflict and the evidence. Implement work on it waits until the developer resolves the conflict; a Research ticket may capture the open decision. Never edit project rules from this skill.

## Step 5: Draft the breakdown

Read the installed `to-tickets` instructions and apply its planning principles. This skill does the drafting; `to-tickets` is not invoked and its publishing step does not run.

- **Vertical slices.** Each Implement ticket is a narrow, complete, verifiable slice. Prefactoring comes first.
- **Expand–contract** for a wide mechanical refactor that no vertical slice can land green: expand, migrate in batches, contract.
- **Sequencing and blocking edges.** Order tickets so blockers come first.
- **Granularity review.** The developer judges whether tickets should merge or split.

**Size.** Plan each ticket so a frontier model can complete it within a fresh working context of fewer than 150,000 tokens, counting instructions, relevant code and documents, conversation, tool output and room for its own work. This is a planning judgment, not a description-length limit or a measured fact; without code access, say the estimate is unverified. When work is too large, propose smaller meaningful tickets and get the developer's approval of the split.

**Dependencies.** For each dependency you identify:

1. Explain it in one line: which ticket waits for which, and why.
2. Ask the developer to confirm it. Only confirmed dependencies become blocking relationships.
3. Never guess a Research result to fill in a dependent Implement ticket. Either defer that Implement ticket until the research is done, or limit it to what is already confirmed; ask which.

**Writing.** Load the `i-have-adhd` rules (Step 0), then write every title and description in English following them, applied to a ticket: the outcome first, one bounded statement per bullet, numbered steps for procedures, concrete values, no preamble, recap, filler or idioms. Its list cap shapes presentation only: group items under headings; never drop scope or a criterion. Use the description format in [references/ticket-format.md](references/ticket-format.md).

## Step 6: Preview and breakdown review

Show the preview:

```
5 tickets for Orders Service

1. Export orders as CSV — Implement
   Adds a CSV download of the filtered order list for support staff.
2. Choose the PDF invoice library — Research
   Compares two libraries against our hosting limits and recommends one.
...

Dependencies
- 3 waits for 2: the invoice layout depends on the chosen library.
```

- Total count, then one numbered entry per ticket: title, nature, and a one-sentence summary with just enough to understand the task and pick an assignee. No implementation detail: no routes, status codes, file or function names. Those belong in the description.
- Confirmed dependencies in plain words below the list. Proposed, unconfirmed ones are asked as questions, not listed as agreed.
- The developer may see any full description on request ("show 3").

The developer may remove, edit, merge or split tickets. After each change, refresh the preview and ask only newly necessary questions; never restart the interview. Move on when the developer accepts the breakdown.

## Step 7: Priority

Ask for priority after the breakdown is accepted. Offer the priorities the Linear connector actually supports, including **No priority** (Linear: No priority, Urgent, High, Medium, Low).

- One answer applies to the whole batch by default; accept per-ticket exceptions ("High, but 4 is Low").
- An ambiguous phrase ("not urgent", "normal", "soon") gets a clarifying question with the candidate values. Never map it silently.

## Step 8: Assignee

Ask for the assignee after priority.

- Resolve names through Linear MCP among the users who can be assigned in the team.
- Ambiguous name: show distinguishing details (full name, display name, email) and ask.
- Offer **Leave unassigned**.
- One answer applies to the whole batch by default; accept per-ticket exceptions.
- Never assign the lead developer, or anyone, without the developer choosing them.

## Step 9: Final confirmation

Ask exactly: "Create these N tickets in Linear?" with N as the current count. Do not repeat the preview.

- The approval covers the current ticket content, priorities, assignees and confirmed dependencies.
- A material change after approval (content, count, project, priority, assignee, dependency) needs a new "Create these N tickets in Linear?".
- No answer, or anything other than a clear yes, creates nothing.

Initial status is not asked: the team's default initial status applies.

## Step 10: Creation through `code2b-report`

After a clear yes:

1. Build the ticket-creation request (format below).
2. Call the Skill tool with skill `code2b-report` and the request JSON as its arguments. Invoking another skill from inside this one is expected and works. This call is the handoff: reading `code2b-report`'s files and running its steps yourself is not.
3. Let `code2b-report` run its action 7: it makes every create and relationship write.
4. Answer from its returned results (below).

If `code2b-report` is unavailable, show the prepared request, say nothing was created, and stop.

The request is the ticket-creation request that `code2b-report` validates (action `create-approved-tickets`, caller `code2b-tickets`): the confirmed project and team, every ticket's complete English title and description, its nature, priority and assignee (explicit "No priority" and "unassigned" included), the confirmed dependencies, and the approval (the question asked and the developer's verbatim answer). Use the preview numbering as the ticket order.

`code2b-report` returns a result per ticket and per relationship.

**Full success** (every ticket confirmed created with the approved attributes, every approved relationship confirmed): your entire reply is the links to the created tickets, one per line, in preview order (a polish handoff adds its one return line). Nothing else: no intro line, no recap of attributes, statuses or relationships from `code2b-report`'s result, no offer, no next step.

**Anything else:**

1. State the problem in one line.
2. Group the outcome: **created** (confirmed, with links), **not created** (confirmed by evidence), **uncertain** (sent but unconfirmed), and **not attempted**.
3. Report a failed or uncertain relationship separately from ticket creation: the tickets exist; the blocking link does not, or is unconfirmed.
4. Name the tickets and relationships the developer should retry. For uncertain ones, say what to check first.
5. Do not retry automatically. When the developer asks for a retry, send `code2b-report` only the remaining items, with the confirmed identifiers of created tickets, so nothing is created twice.

Keep the confirmed results in this conversation. No background service, polling loop or persistence file.
