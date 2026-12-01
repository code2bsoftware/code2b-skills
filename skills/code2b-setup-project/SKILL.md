---
name: code2b-setup-project
description: Set up or re-check a repository for the Code2b custom-skill workflow. It finds missing project documentation and fills it through a thorough developer interview (ADRs in docs/adr/, docs/GLOSSARY.md, docs/CODING_STANDARDS.md). It imports the approved docs/COMPANY_STANDARDS.md copy (placed by the developer, or copied from a local or cloud location the developer names), configures and verifies Linear/Slack MCP integrations and the project's Slack channel and Canvas reporting destinations, and maintains the "Code2b workflow" section of the root CLAUDE.md. Each item needs its own explicit developer approval. Use it whenever a repository needs Code2b setup, whenever docs/ or a required project document is missing, empty or unusable, whenever the CLAUDE.md workflow section says mandatory setup is incomplete, or whenever the developer wants to re-run, re-verify or repair project setup or reporting destinations. Also use it as the reference for the shared contract that all Code2b custom skills follow. Do not use it to assess the risk of a specific ticket; that belongs to code2b-ticket-review.
---

# code2b-setup-project

This skill prepares a repository for the Code2b custom-skill workflow. It sets up three things:

- **Project documentation**: ADRs, GLOSSARY and CODING_STANDARDS, plus an imported COMPANY_STANDARDS copy.
- **Reporting configuration**: the Linear/Slack integrations and the project's Slack channel and Canvas.
- **Shared operating rules**: the contract that every custom skill follows (see "Shared contract for custom skills" below).

It keeps global skills and company rules separate from project documentation and configuration.

Assessing the risk of tickets belongs to `code2b-ticket-review`, not to this skill.

**Out of scope:**

- assessing the risk of specific tickets
- implementing ticket requirements
- writing or splitting tickets
- unsolicited repair of application code
- implementing the `code2b-report` skill or its transports
- rewriting third-party skills

## Ground rules that apply to every step

These rules apply all the way through setup. They come first because most setup mistakes break one of them.

**Each item needs its own approval.** Before each setup item, present all of the following:

- the exact proposed action
- the target workspace, project or file
- the resource name
- the permissions involved
- the relevant configuration or content changes

Then get separate, explicit developer approval immediately before you execute that item.

- This rule covers every resource creation, MCP configuration change, documentation file creation or update, COMPANY_STANDARDS import, and the CLAUDE.md entry point.
- Approving the overall plan does not authorize any single item in it.
- If an approved item changes, get approval again before you proceed.
- Never execute a rejected item.

**Mandatory items cannot be waived or skipped.** If the developer declines or withholds approval for a required item, do the following:

1. Explain why the item is mandatory.
2. Pause setup at that point.
3. Do not continue with independent items as a way around the pause.
4. Do not mark setup complete or allow downstream implementation through the shared workflow until every mandatory requirement is met.

The developer may cancel the session or ask for a revised proposal that complies with these rules. A refusal never authorizes execution without consent. Keep the work already completed, and show the exact outstanding requirement so that setup can resume later.

**Never invent anything.**

- Do not invent rules, ADRs, conventions or architectural decisions to fill empty files or directories.
- Do not present proposed decisions as existing facts.
- Particular projects, tickets, invoked skills and their versions are not hardcoded assumptions. Project-specific values belong in project configuration.

**Inspect before you create.**

- Inspect existing integrations and resources first, and reuse confirmed matches instead of creating duplicates.
- Verify ownership and the intended workspace before you make changes.
- An access failure or an uncertain remote result does not prove that a resource is absent. Report the uncertainty and resolve it before you attempt any creation that could duplicate it.

**Handle secrets safely.**

- Never invent credentials.
- Never ask for secrets in chat.
- Never store secrets in project documents.
- Never claim that authentication succeeded unless you have verified it.
- Obtain credentials only through an appropriate secure configuration flow.

**Respect the reporting boundary.** Delegate every log write, and every Linear or Slack write made through MCP, to `code2b-report`. This includes approved creation of remote resources. Creating or editing standards, other setup documents, and local MCP configuration are separately approved setup actions, not reporting writes. See "Reporting dependency" and "Shared contract for custom skills" below.

## Step 0: Required skills

Setup depends on three skills:

- `mattpocock-skills:grilling` and `mattpocock-skills:domain-modeling`: the documentation interview (see Step 2);
- `i-have-adhd:i-have-adhd`: the writing style of every project document setup writes into `docs/` (see "Writing project documents"). It is a user-invoked skill (`disable-model-invocation: true`), so the Skill tool cannot load it. It counts as available when its rules are in this session: either you can read its installed `SKILL.md` (search `~/.claude/plugins/` and `~/.claude/skills/` for `skills/i-have-adhd/SKILL.md`, then the project's `.claude/skills/`), or the developer has run `/i-have-adhd:i-have-adhd` in this session.

On every run, before any other step, check that all three skills are available to you.

If any is missing, setup does not start. Tell the developer exactly which skill is missing and offer two options:

1. **You install them**, after the developer approves: install the `mattpocock-skills` plugin (provides grilling and domain-modeling) and the `i-have-adhd` plugin (it then counts as available once you can read its `SKILL.md`), or copy the skill folders into `~/.claude/skills/` (all projects) or the project's `.claude/skills/` (this project only). Then check the names the skills are registered under and use exactly those names.
2. **The developer installs them** and runs setup again.

Until all three skills are available, do no setup work: no state inspection, no interview of your own or questions in its place, and no document, integration or CLAUDE.md item. Never guess a skill name.

## Writing project documents

Every project document setup writes or changes in `docs/` is written **in English** and **with the `i-have-adhd` skill**. This is mandatory: there is no write into `docs/` without it. It covers:

- ADRs in `docs/adr/` (and package-level `*/docs/adr/`);
- `docs/GLOSSARY.md` (or its glossary map);
- `docs/CODING_STANDARDS.md`, including its "Integrations" and "Mutation testing" sections.

How:

1. Before drafting any of these files, load the `i-have-adhd` rules in this session: read its installed `SKILL.md` in full (read-only; never modify or copy it into the project), unless the developer already ran `/i-have-adhd:i-have-adhd` here. Name the file you read in the approval preview.
2. Draft the file content in English following its rules, applied to a document instead of a chat reply: the rule or decision first, one bounded statement per bullet, numbered steps for procedures, related items grouped under headings, concrete values instead of vague wording, no preamble, recap, filler or idioms.
3. Its list cap shapes presentation only: group items under headings instead of dropping them. Never omit, shorten away or merge a rule, term, decision or approved detail to fit the style.
4. The interview itself may run in the developer's language; only the written files must be English. Translate the developer's confirmed answers faithfully; when a translation could change the meaning, show both versions and ask.
5. Show the developer the final styled English content in the approval preview (Step 3); approval covers exactly that text.

If `i-have-adhd` is unavailable when a `docs/` write is due, do not write: pause that item as in Step 0.

**Exception:** `docs/COMPANY_STANDARDS.md` is imported verbatim (Step 4). It is never restyled, translated or rewritten with `i-have-adhd`.

## Step 1: Inspect the current state

Run this step on every invocation, including first runs and re-runs. Before you propose any action, inspect what actually exists:

- the documentation
- the configuration
- the integrations
- the remote resources

**Re-verify previously completed items.** Do not assume they still work.

**Check for application code.** Determine whether project documentation and application code exist. A Git directory, tooling configuration, or an empty scaffold does not by itself count as an implemented application.

**Check every mandatory setup output:**

- project ADR documentation in `docs/adr/` (and package-level `*/docs/adr/`, if present)
- `docs/GLOSSARY.md` (or its glossary map)
- `docs/CODING_STANDARDS.md`, including the project's documentation-report Slack channel name and Canvas ID or a reliably resolvable Canvas reference
- the imported `docs/COMPANY_STANDARDS.md` copy
- the root `CLAUDE.md` entry point with its managed "Code2b workflow" section
- the reporting destinations: the Slack channel and Canvas, and any required Linear project resources
- the required Linear/Slack MCP integrations, verified to work
- whether `code2b-report` is available and can handle the required destinations (see "Reporting dependency")
- the root `.gitignore` ignores the handoff files `docs/*_implement_handoff.md` and the local workflow state `.code2b/` (see Step 8)

Also check the CodeRabbit MCP integration (see Step 5), the mutation-testing profiles (see Step 9) and the VS Code review-page opener (see Step 10). Each is requested whenever it can be set up, but none is a mandatory setup output: if one cannot be set up or the developer declines, setup can still complete.

**Read and respect all existing documentation.** Use it as context.

**Act on the result:**

- **If something is missing:** offer only the items that are missing, incomplete, or verified as not working. Do not regenerate complete documents, re-import an existing valid COMPANY_STANDARDS copy, or recreate working integrations, channels or Canvases.
- **If everything is in place:** if every required item is complete and working, report that no setup changes are needed and perform no writes.

## Step 2: Documentation interview

**When the interview is triggered.** Run it if `docs/` is missing or empty, or if any required project document is missing or unusable. It is triggered even when other docs already exist. The required documents are:

- project ADR documentation
- GLOSSARY
- CODING_STANDARDS

COMPANY_STANDARDS is also required, but it is imported in Step 4. Never author it through the interview.

**Which skills to use.** Run the documentation interview automatically, without asking the developer to type a command. Matt Pocock's `grill-with-docs` only calls two skills and cannot be invoked by the model, so call those two skills directly with the Skill tool, exactly as `grill-with-docs` does:

1. `mattpocock-skills:grilling`
2. `mattpocock-skills:domain-modeling`

Do not modify the original `grill-with-docs` or any other plugin skill. Step 0 has already confirmed that both skills are available.

Use the same two skills in every case. Only the context and the prompt differ.

**What to tell the interview skills.** Pass them the relevant context and the rules that apply. Then verify their output; do not assume they followed them. The rules include:

- **The written files are English and styled with `i-have-adhd`** (see "Writing project documents"); the skills' drafts are input to that step, not final file content.
- **File locations override `domain-modeling`'s defaults.** The glossary goes to `docs/GLOSSARY.md` (not the repository root) and ADRs go to `docs/adr/`. If `docs/` does not exist, create it in the project root.
- Existing valid content is preserved and used as interview context.
- The proposed files are presented to the developer and written only after approval (see Step 3).
- Decisions and conventions are not invented.

Question the developer thoroughly before you create or complete any document.

### Missing or incomplete documentation, no application code (greenfield)

Supply a greenfield interview prompt:

- **Set expectations.** Explain that there is no implementation to infer decisions from.
- **Ask about intent.** Ask about the intended project name, the product or domain, the architecture, the constraints, and the desired coding conventions.
- **Collect Linear details.** Collect the intended Linear project and team. Check whether Linear MCP exists, and identify any missing integration setup instead of assuming it is available.
- **Collect Slack details.** Collect the Slack channel and Canvas names or references, and resolve their IDs where possible.

Missing integrations stay explicit dependencies; never treat them as successful connections.

Use the answers to propose project ADRs, GLOSSARY and CODING_STANDARDS. For a fresh project, the interview establishes future intent. Elicit intended decisions; do not invent an implementation.

### Missing or incomplete documentation, with application code (existing project)

1. **Gather code evidence.** Inspect the existing code, and pass the relevant structure, patterns, dependencies and evidence to the same interview skill.
2. **Supply an existing-project prompt.** Ask targeted questions about the implementation, its rationale, unclear domain concepts, and legacy constraints, while respecting existing documents.
3. **Collect or confirm integration details.** Collect or confirm the project name, the Linear project and team, MCP availability, and the Slack channel and Canvas details, if these are not already reliably documented.

For existing code, the interview establishes observed behavior and confirmed intent:

- **Keep the two apart.** Distinguish observed behavior from intent the developer has confirmed.
- **Do not redesign.** The interview is not permission to redesign or rewrite the application. Make no unsolicited code changes.

## Step 3: Propose and write project documents

After the interview, prepare these documents:

- `docs/adr/`, containing the confirmed architecture decisions
- `docs/GLOSSARY.md`
- `docs/CODING_STANDARDS.md`

Complete the missing information through the interview before you propose the documents.

- **Style.** Draft every file per "Writing project documents" (English, `i-have-adhd` invoked first).
- **Approval.** Present the proposed files, and get developer approval for each one before you write it.
- **Existing documents.** Do not regenerate existing documents indiscriminately. Preserve valid content and complete only what is missing or unusable.
- **No filler.** Do not invent ADRs or conventions just to fill a directory.

## Step 4: Import COMPANY_STANDARDS

After the project-documentation step, if `docs/COMPANY_STANDARDS.md` does not exist, offer the developer two ways to import the approved copy and let them choose:

1. **The developer places the file.** The developer copies the approved COMPANY_STANDARDS.md into `docs/COMPANY_STANDARDS.md` themselves. When they say it is done, verify that the file exists and is non-empty.
2. **The harness copies the file from a location.** The developer gives the location of the approved file: a local path on their computer, or a cloud location (for example a URL or a file in a connected drive). Read the source with the tools available in this session (file access for a local path; an authenticated connector for a private cloud location; a fetch only for a public URL). Show the developer the source, the target `docs/COMPANY_STANDARDS.md`, and the start of the content, get approval, then write the content **verbatim**: no edits, summaries or reformatting. After writing, verify that the target matches the source.

If the source cannot be read (missing file, no access, no connector for that cloud service), say exactly what failed and offer option 1. Never reconstruct the content from memory, a partial read, or another document. Setup is not complete until `docs/COMPANY_STANDARDS.md` is in place; re-check it on the next run.

- **Copy, never author.** Generating company rules from the interview or inferring them from code is never an import. COMPANY_STANDARDS comes only from the approved source.
- **Existing copy.** If the copy already exists, preserve it instead of overwriting it. If the supplied source conflicts with the existing copy, ask for clarification.
- **Approval.** Option 2 writes a file, so it is a setup item and needs its own approval. Option 1 needs no write by this skill, only the verification.

The supplied company standards may conflict with the project documents you have just prepared. Disclose those conflicts and apply the agreed precedence (see rule 2 of the shared contract). Do not silently rewrite either source.

## Step 5: Integrations and reporting destinations

`code2b-setup-project` is responsible for the following, with explicit developer permission:

- creating and configuring missing Linear/Slack MCP integrations
- creating the required project destinations, including the Slack channel and Canvas

Do not just hand the developer an unresolved setup checklist when you can perform the required action with the capabilities available.

**Configure MCP connections locally.**

- Configure missing MCP connections using the mechanism the developer's environment supports.
- Authentication and permission grants may need developer interaction. Follow the secret-handling rules above.
- Local MCP configuration changes are separately approved setup actions, not log writes.

**Create remote resources through `code2b-report`.**

1. Create the approved missing Slack channel and Canvas, plus any explicitly approved required Linear project resources, using supported operations. All Linear and Slack remote writes, including approved resource creation, go through `code2b-report`.
2. If provisioning requires an operation that `code2b-report` or the connector does not support, expose that capability requirement and obtain a supported path. Do not bypass the reporting boundary.
3. This step does not authorize creating Linear tickets.

**Record the Linear project and team.** Write the confirmed Linear project and team into `docs/CODING_STANDARDS.md`, so other skills (`code2b-ticket-review`, `code2b-report`) know which Linear project and team this repository uses. Recording needs developer approval.

**Verify, then record.** Record the resolved references in CODING_STANDARDS only after you have verified each of the following:

- that the channel and Canvas were created successfully or can be accessed
- that the connector supports the required operations
- that the necessary permissions are in place

Recording is itself a setup item and needs developer approval.

**Requirements for project documentation reports on the Slack Canvas:**

- **Where it is defined.** Define the project's documentation-report Slack channel name, and its Canvas ID or a reliably resolvable Canvas reference, in project CODING_STANDARDS. Every project Slack channel belongs in CODING_STANDARDS, in a separate "Integrations" section together with the Linear project and team, kept apart from the coding rules. These are destination addresses only; no issues are ever written there. The one exception is the global `skill-issues` channel: it is not tied to any project, so it stays in `docs/COMPANY_STANDARDS.md` and is never copied into CODING_STANDARDS.
- **Missing values.** If values are missing, ask the developer, and record them only after explicit approval. If CODING_STANDARDS does not exist yet, get approval to create it with confirmed content.
- **Prove connector support.** Before relying on the integration, verify that `code2b-report` can use the actual Slack MCP connector to read the Canvas and append to it with the necessary permissions. Slack API support alone does not prove that the connector supports it.

**CodeRabbit MCP.** Check whether a CodeRabbit MCP integration can be set up for this project (the developer's environment, the repository host and the CodeRabbit plan must support it). If it can, ask the developer to set it up, as its own approval item, following the secret-handling rules. After verifying in the session which read tools it actually exposes and that they work, record it in the "Integrations" section (its name and the repository it covers, addresses only), with approval. Do not write tool names you have not verified, and do not configure write access to PRs for this workflow.

Tell the developer plainly what it gives: MCP is pull-only, so the workflow fetches CodeRabbit findings on demand when PR findings mode runs, and CodeRabbit's review state when `code2b-code-review` checks clearance for the final human review; it is not a webhook and nothing notifies the session when CodeRabbit finishes. If it cannot be set up or the developer declines, record nothing and say what follows: after every final review whose changes go to CodeRabbit, the developer pastes CodeRabbit's "Prompt for AI agents" (or its findings), or states explicitly that CodeRabbit completed its review with zero findings.

**Partial completion.** If permissions, authentication or tooling prevent completion, report the following instead of claiming setup is finished:

- the exact remaining dependency
- the actions already completed

## Step 6: Reporting dependency

`code2b-report` owns log writes and Linear/Slack delivery. This skill configures destinations and defines required report contents. That does not mean `code2b-report` or its transports have already been implemented.

Verify that `code2b-report` can do all of the following:

- handle the required destinations
- preserve the requested content
- return a confirmed, failed or unconfirmed delivery status

If the skill or a necessary capability is unavailable, expose the dependency. Never silently fall back to direct writes.

## Step 7: Project entry point (CLAUDE.md)

Create or update `CLAUDE.md` at the repository root, alongside `docs/`. This needs its own separate, explicit developer approval.

CLAUDE.md is a concise entry point for navigation and workflow. It must not duplicate standards, domain documents or skill instructions.

**If the file already exists:**

- Read it, and update the managed workflow section in place.
- Preserve unrelated content.
- Do not add a duplicate section.
- Surface any conflicting existing instructions for resolution instead of silently overriding them.

**What the section must say.** The workflow section must communicate the following:

```markdown
## Code2b workflow

Before implementation:
- Read docs/COMPANY_STANDARDS.md and docs/CODING_STANDARDS.md.
- Read docs/GLOSSARY.md or its glossary map and the ADRs relevant to the affected area.
- When project CODING_STANDARDS.md conflicts with COMPANY_STANDARDS.md, follow CODING_STANDARDS.md for this project.
- If mandatory setup is incomplete, run code2b-setup-project and complete the required setup before implementation.
- Delegate every log write and every Linear/Slack write through MCP to the report skill. Do not perform these writes directly or bypass report if it is unavailable.
- Final review: the developer invokes code2b-code-review (ticket review) or code2b-code-review release (release review); it includes mutation hardening through code2b-hardener. Do not invoke code2b-hardener directly.
- Final human review: after CodeRabbit reports zero findings on the pushed head, code2b-code-review shows the review page (code2b-visualize). Approve logs comment summaries to docs/logs/comments.md and ends with "Ready to merge"; the developer merges.
```

**Rules for the section:**

- **Match the real layout.** Adapt the navigation pointers to the project's verified document layout.
- **No copied content.** Do not copy coding conventions, architectural decisions or reporting destination values into CLAUDE.md.
- **Narrow reporting rule.** The reporting rule does not route ordinary source-code edits, or edits to approved project documents, through `code2b-report`.

This root instruction reinforces the explicit requirements in individual skills; it is not a technical enforcement hook. The CLAUDE.md entry point is a mandatory setup output, so verify it on every later setup run.

## Step 8: Ignore rules for local workflow state

Two kinds of local workflow state must never be committed:

- `code2b-implement`'s per-ticket handoff files `docs/<ticket-id>_implement_handoff.md` → pattern `docs/*_implement_handoff.md`;
- the `.code2b/` directory: `code2b-hardener` run state (`.code2b/hardener/runs/<run-id>/` with manifest, reports, logs), release-review handoffs, and `code2b-visualize` review sessions (page state, Approve events with original comments) → pattern `.code2b/`.

Ensure the root `.gitignore` contains both patterns. Each missing pattern is its own approval item; create or update `.gitignore` preserving existing content. Both are mandatory setup outputs; verify them on every run with `git check-ignore`. The mutation histories `docs/log/diff_mutations.md` and `docs/log/full_mutations.md` and the review-comment log `docs/logs/comments.md` are project logs written through `code2b-report`; never ignore them.

## Step 9: Mutation-testing profiles (optional)

`code2b-hardener` runs mutation testing with one **profile** per language (fields in `code2b-hardener`'s `references/profiles.md`). Profiles live in project `docs/CODING_STANDARDS.md`, section "Mutation testing", and override defaults in the read-only `docs/COMPANY_STANDARDS.md`.

1. Detect the application languages in the repository and any existing profiles or company defaults.
2. For a language without a profile, propose a concrete compatible profile: tool and version, supported language version, commands, operators, isolation, timeout handling, structured results, test services with reset steps (test-only targets; never production), and any standing exclusions the developer wants to record with approver and date.
3. Before recording, verify in this session that the tool actually runs in this project (for example its version command and a listing or dry run). Installing a tool, or changing dependencies or configuration for it, is its own approval item. Never record a tool as verified when it was not run.
4. Writing the "Mutation testing" section is its own approval item.

This step is optional: without a profile, the final review's hardener proposes one at review time and hardening cannot pass until a profile is approved or the developer explicitly accepts the unexecuted scope.

## Step 10: VS Code review-page opener (optional)

The final human review shows its page in VS Code's Simple Browser through a small opener extension bundled with `code2b-visualize` (it accepts only `127.0.0.1` / `localhost` URLs). Check that the `code` CLI is on PATH and whether `code --list-extensions` lists `code2b.code2b-visualize-opener`. If it is missing, installing it (`python3 -I <code2b-visualize skill dir>/scripts/c2bviz.py install-opener`) is its own approval item; verify it afterwards with `code --list-extensions`.

Without it, setup can still complete: the review page then opens through the VS Code command "Simple Browser: Show" with the URL the workflow prints.

## Mandatory setup gate

Downstream implementation in this workflow requires three things to be complete:

- the required project documentation
- the reporting destinations
- the required integrations, verified to work

`code2b-ticket-review` may still run a fallback assessment that diagnoses an incomplete project. That assessment does not authorize implementation past this setup gate.

This gate is a workflow instruction, not a claim that a technical enforcement hook exists. Any future hard enforcement mechanism must be explicitly designed and verified.

## Scope and documentation layout

- **Where skills live.** Custom skills are installed at user level in `~/.claude/skills/`. This skill is installed in `~/.claude/skills/code2b-setup-project/`.
- **COMPANY_STANDARDS is read-only.** For now, each repository keeps a copy of the company rules in `docs/COMPANY_STANDARDS.md`. The copy stays read-only during project work and retrospectives. Copying an approved source in the first place is a setup action, not permission to change company rules arbitrarily.
- **Project documents evolve.** Project `docs/CODING_STANDARDS.md`, GLOSSARY/GLOSSARY-MAP, and the ADRs in `docs/adr/` and package-level `*/docs/adr/` evolve during development, with developer approval. Every such write is in English and uses the `i-have-adhd` skill, as described in "Writing project documents".
- **No filler.** Do not invent rules or architectural decisions to fill empty files. Present proposed project-document content, and get developer approval before creating or changing it.

## Shared contract for custom skills

This contract and the reporting rules that follow are part of the shared custom-skill setup. Follow them in this skill too.

1. **Read first.** Before you explore an affected area, and before you write or change code, read the available standards, the glossary or glossary map, and the relevant ADRs. A map guides further reading; it does not replace the documents it points to. Judge an ADR's relevance by its content, not by hardcoded numbers.
2. **Precedence.**
   - Where project CODING_STANDARDS and COMPANY_STANDARDS prescribe conflicting rules for the same issue, project CODING_STANDARDS wins.
   - If project standards are missing, a verified existing code pattern takes precedence over a conflicting company convention, for legacy compatibility. Report the deviation explicitly, and do not claim full compliance.
   - None of this justifies ignoring security problems.
   - Escalate unresolved ADR conflicts for a human decision.
3. **Missing documents trigger investigation.** Missing, empty or placeholder documents automatically trigger an investigation of:
   - available CONTEXT/glossary files
   - CLAUDE/AGENTS files
   - root and package READMEs
   - code structure
   - dependencies
   - migrations
   - configuration
   - `.env.example`

   Do not ask permission merely to investigate. An access failure is not evidence that a document does not exist.
4. **Evidence.**
   - Keep documented rules apart from conclusions inferred from code.
   - State your sources, limitations and uncertainties.
   - Do not fabricate evidence or expose secrets.
   - For database investigation, use schemas and migrations by default. Live database access needs separate approval.
5. **Invoking other skills.** Pass relevant context and the applicable rules to the skills you invoke, then verify their output. A file reference alone is not proof that something was read. Do not rewrite third-party skills globally.
6. **Security problems.** Report security problems, and stop work on the affected part until a human decides. Unsolicited code repair is explicitly prohibited.
7. **Reporting writes.**
   - Delegate every log write, and every Linear or Slack MCP write, to the `code2b-report` skill.
   - Prepare the reporting payload, and use the delivery result that `code2b-report` confirms. Do not bypass it with direct file or MCP writes.
   - This includes implementation change-log entries and project documentation reports.
   - Creating or editing standards and other setup documents is a separate, developer-approved setup action, not a reporting write.
8. **Setup comes first.** `code2b-setup-project` must be run before the other code2b skills, and `docs/CODING_STANDARDS.md` must exist for the workflow to function.

If a COMPANY_STANDARDS copy lacks approved rules, do not modify it incidentally during a project session. Updating the company source, or distributing a revised approved copy, needs separate approval.

### Project documentation issues (Slack Canvas)

- **What to append.** The AI invokes `code2b-report` to append concise `docs-issues`/`standards-deviations` entries to the project's configured Canvas. Each entry covers:
  - the project
  - the missing document, the uncovered case, or the deviation
  - references
  - the inferred pattern
  - the decision used to proceed

  These entries should give enough evidence to be useful for future documentation updates.
- **Avoid duplicates.** Check existing entries before you request an append. Report the same unchanged absence of documentation only once per project.
- **Never overwrite or log locally.** Do not overwrite existing Canvas content, and do not create a local standards-deviations log.
- **CODING_STANDARDS is a rulebook, not an issue log.** It holds the coding and architecture standards. Never write documentation issues into it. Only after a documentation issue has been resolved is the outcome of that resolution written into CODING_STANDARDS as a rule, with developer approval.
- **When reporting is not possible.** If configuration or delivery capability is missing, show the prepared report with an explicit notice that it was not delivered. Ticket assessment may continue through the fallback, but the report has not been delivered.

### Global skill complaints

- **Where the destination is defined.** The global `skill-issues` Slack channel is defined in each repository's `docs/COMPANY_STANDARDS.md` copy. It is not defined in project CODING_STANDARDS, and it is not hardcoded in a skill.
- **How complaints arrive.** People may submit complaints directly. They may also explicitly invoke `code2b-report` to select `skill-issue`, answer its questions, and have it deliver the report. That interactive reporting flow belongs to `code2b-report`.
- **Keep them separate.** Do not mix these complaints with project documentation reports, and do not collect complaints in the background.
- **Missing configuration.** COMPANY_STANDARDS stays read-only during project work. Missing global configuration requires an approved company-level update.

### Mutation hardening and histories

The final review (`code2b-code-review` for a ticket, `code2b-code-review release` for a release) includes mutation hardening by `code2b-hardener` (`diff-and-impact` for a ticket review, `full` for a release review). The hardener is internal: only the review coordinator invokes it, and only the developer starts a final review. Approved test-only repairs are performed by `code2b-implement` and returned to the same review coordinator. The hardener keeps local run state in the ignored `.code2b/hardener/runs/`; the review coordinator delegates the append-only histories `docs/log/diff_mutations.md` and `docs/log/full_mutations.md` to `code2b-report`. Mutation history is separate from the code-changes log and from implementation handoffs.

### Implementation change history

After a successful final ticket review, `code2b-code-review` supplies all the information and invokes `code2b-report`, which appends the entry to `docs/log/code-changes.md`. This is the only automatic trigger (a hardener run alone never triggers it, and a ticketless release review gets no ticket-scoped entry); the minor-finding triage mode of `code2b-code-review` never triggers it. The developer can also report `code-changes` manually through `code2b-report`; then the developer is always interviewed for the low-risk/high-risk section. The implementation skill (`code2b-implement`) reports nothing. The entry fields, format and file rules are defined in `code2b-report`.

### Implementation handoff file

`code2b-implement` keeps one git-ignored handoff file per ticket, `docs/<ticket-id>_implement_handoff.md` (for example `docs/cod-868_implement_handoff.md`), whose first line is the ticket ID, and appends an entry after any implementation work (format and index rules in `code2b-implement`). It is workflow state, not a report or log, so it is written directly, not through `code2b-report`. Low-risk and high-risk items carry indexes `{1: description}` per ticket and category, starting at `1` for a new ticket; the index identifies a record and takes precedence, but descriptions are always read to detect a task already recorded. `code2b-code-review` reads the file for the final review, and `code2b-report` reads it for the change-log entry.

Cleanup happens in `code2b-implement`: when it starts work on a ticket and finds a handoff file of another ticket, it deletes that file automatically if all its items are already in `docs/log/code-changes.md`; otherwise it shows the unlogged items and deletes the file only after the developer agrees.

### PR findings mode

CodeRabbit findings on an existing PR are processed in a separate mode coordinated by `code2b-ticket-review`: minor, trivial and info findings are triaged by `code2b-code-review` (read-only), critical and major findings are automatically `elevated` and handled with the developer, missing or unrecognized severities wait for a developer decision, approved fixes are executed by `code2b-implement`, and the user-invoked final review of `code2b-code-review` reviews the complete ticket diff from the original ticket base. In this mode the number of `elevated`/`unknown` findings never blocks or splits the ticket; unclear parts wait locally. Findings are read on demand through the CodeRabbit MCP integration when it is set up (no webhook), otherwise the developer pastes CodeRabbit's "Prompt for AI agents" or the findings, which `code2b-code-review` asks for after each final review. Push, PR publication and merge stay outside the workflow.

### Final human review

After CodeRabbit completes a review of the pushed ticket head with zero findings (fetched through its MCP integration, or explicitly confirmed by the developer), `code2b-code-review` invokes `code2b-visualize`. It shows the complete ticket diff and before/after dependency diagrams in VS Code; Approve unlocks once every elevated block (one per High-risk item, located by its `reference`) has been opened. Optional comments on new or modified lines are summarized with `i-have-adhd`, appended by `code2b-report` to the shared `docs/logs/comments.md` (summaries and metadata only), and committed and pushed alone by the coordinator. The result is "Ready to merge"; the developer merges. The log feeds a project lead's later, explicitly started retrospective; comments never change code, standards, ADRs, the glossary or skills automatically.

**Identity.** When an AI report or entry needs a person's identity and it is not explicitly known, ask for it. If the user declines, record the exact marker `nepoznat (pitan)` ("unknown, asked"). Do not infer identity from a local account or Git configuration, and do not claim that the user was asked when they were not.

### Retrospective

- **Which skill.** Use the existing `/retro` skill without modifying its instructions.
- **Who runs it.** One developer coordinates a retrospective when issues accumulate. Not every developer runs one after every session.
- **Supply the sources.** Explicitly supply the relevant reports and any linked session histories that are available. Do not assume the skill discovers Slack sources on its own.
- **What the sources inform.** Project reports inform proposed changes to project ADRs, GLOSSARY and CODING_STANDARDS. Global skill complaints inform proposed changes to the custom skills.
- **Approval.** Every change needs explicit developer approval. COMPANY_STANDARDS stays read-only.
- **No universal rules.** Do not promote a project-specific convention into a global skill as a universal rule.
- **Reporting.** Any reporting writes this workflow starts must also go through `code2b-report`. That requirement belongs to the surrounding workflow, and it does not require modifying the original third-party `/retro` skill.

### Delivery failures

If `code2b-report`, Linear/Slack MCP, or a required logging capability is unavailable, or if delivery fails:

1. Show the prepared report.
2. State explicitly that it was not delivered or written.

**Do not work around the failure.**

- Do not create an extra local fallback log.
- Do not bypass `code2b-report`.
- Do not repair code or configuration without authorization.
- Do not claim success without confirmation.

The reporting integration still needs repair, and the delivery is still outstanding.
