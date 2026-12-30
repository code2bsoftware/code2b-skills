---
name: code2b-setup-project
model: opus
effort: medium
allowed-tools: Bash(printenv CLAUDE_EFFORT)
description: Set up or re-check a repository for the Code2b custom-skill workflow. It fills missing project docs through a developer interview (ADRs, glossary, coding standards), asks the 12 Project choices questions and records the answers in CODING_STANDARDS, imports the approved company standards and re-imports them when the project's copy is an older version, verifies the Linear MCP integration (Slack MCP is optional) and the identities of the project's lead developers, migrates old log layouts, and maintains the "Code2b workflow" section of the root CLAUDE.md. Once setup is complete, it offers to hand the session to code2b-tickets. Use it whenever a repository needs Code2b setup, whenever docs/ or a required project document is missing, empty or unusable, whenever the CLAUDE.md workflow section says mandatory setup is incomplete, or whenever the developer wants to re-run, re-verify or repair project setup, reporting destinations, the log layout or the recorded leads (adding, removing or replacing a lead). Also use it as the reference for the shared contract that all Code2b custom skills follow. Do not use it to assess the risk of a specific ticket; that belongs to code2b-ticket-review.
---

# code2b-setup-project

This skill prepares a repository for the Code2b custom-skill workflow. It sets up three things:

- **Project documentation**: ADRs, GLOSSARY and CODING_STANDARDS with its "Project choices" answers, plus an imported COMPANY_STANDARDS copy at the current company version.
- **Reporting configuration**: the Linear integration (Slack optional) and the project log layout (`docs/history/`, `docs/retrospective/`).
- **Shared operating rules**: the contract that every custom skill follows (see "Shared contract for custom skills" below).

It keeps global skills and company rules separate from project documentation and configuration.

Assessing the risk of tickets belongs to `code2b-ticket-review`, not to this skill.

**Out of scope:**

- assessing the risk of specific tickets
- implementing ticket requirements
- writing or splitting tickets (at the end, setup may hand the session to `code2b-tickets`; see Step 11)
- unsolicited repair of application code
- implementing the `code2b-report` skill or its transports
- rewriting third-party skills

## Model and effort

This skill runs on Opus at effort `medium` (shared contract item 14 in `code2b-setup-project`). At the start of every turn, before anything else:

1. Run `printenv CLAUDE_EFFORT`. When it is not `medium`, or prints nothing, ask `### **Run /effort medium. Is it set?**` and stop. After the answer, run the check again.
2. When the model you run on is not an Opus model, ask `### **Run /model opus. Is it set?**` and stop. After the answer, check again.

Do no other work while a check fails. No answer from the developer waives it.

- **Still wrong after the developer set it:** name the likely cause. The environment variable `CLAUDE_CODE_EFFORT_LEVEL` overrides both the skill and `/effort`; the developer unsets it and restarts the session.
- **Inside a subagent:** return the failed check to the caller, which asks the developer.
- Run exactly `printenv CLAUDE_EFFORT`, never `echo $CLAUDE_EFFORT`: the permission check refuses the variable expansion. Do not check or name an Opus version: the alias `opus` provides the newest one.

## Questions to the developer

Write every question, approval request or choice addressed to the developer as a bold level-3 Markdown heading on its own line, for example `### **Do you wish to create tickets from this session?**`; where headings do not render, use bold text alone. Keep the exact English wording and the order of the interaction. Never claim a larger font, and never use raw HTML or terminal escape sequences. Only developer-facing interaction is formatted this way: documents, ticket content, log entries and request payloads keep their normal formatting. (Shared contract item 9 in `code2b-setup-project`.)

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
- `i-have-adhd:i-have-adhd`: the writing style of every project document setup writes into `docs/` (see "Writing project documents"). It is user-invoked, so the Skill tool cannot load it and your skill list never shows it. Find it as in shared contract item 13.

On every run, before any other step, check that all three skills are available to you.

If any is missing, setup does not start. Tell the developer exactly which skill is missing and offer two options:

1. **You install them**, after the developer approves: install the `mattpocock-skills` plugin (provides grilling and domain-modeling). A missing `i-have-adhd` means the code2b installation is incomplete: the developer re-runs the install step of the code2b README, which links `third_party_skills` (shared contract item 13). Then check the names the skills are registered under and use exactly those names.
2. **The developer installs them** and runs setup again.

Until all three skills are available, do no setup work: no state inspection, no interview of your own or questions in its place, and no document, integration or CLAUDE.md item. Never guess a skill name.

**Wayfinder** (`mattpocock-skills` `wayfinder`) is needed only when the developer chooses it in the intake (Step 1a). It is user-invoked: find and read its installed `SKILL.md` as in shared contract item 13, and say it was read and applied, not invoked. If it is missing when chosen, say so and offer the same two install options, or Grilling instead; never improvise a substitute.

## Writing project documents

Every project document setup writes or changes in `docs/` is written **in English** and **with the `i-have-adhd` skill**. This is mandatory: there is no write into `docs/` without it. It covers:

- ADRs in `docs/adr/` (and package-level `*/docs/adr/`);
- `docs/GLOSSARY.md` (or its glossary map);
- `docs/CODING_STANDARDS.md`, including its "Integrations", "Mutation testing" and "Project choices" sections.

How:

1. Before drafting any of these files, load the `i-have-adhd` rules in this session: read its installed `SKILL.md` in full (read-only; never modify or copy it into the project), unless the developer already ran `/i-have-adhd:i-have-adhd` here. Name the file you read in the approval preview.
2. Draft the file content in English following its rules, applied to a document instead of a chat reply: the rule or decision first, one bounded statement per bullet, numbered steps for procedures, related items grouped under headings, concrete values instead of vague wording, no preamble, recap, filler or idioms.
3. Its list cap shapes presentation only: group items under headings instead of dropping them. Never omit, shorten away or merge a rule, term, decision or approved detail to fit the style.
4. The interview itself may run in the developer's language; only the written files must be English. Translate the developer's confirmed answers faithfully; when a translation could change the meaning, show both versions and ask.
5. Show the developer the final styled English content in the approval preview (Step 3); approval covers exactly that text.

If the `i-have-adhd` rules stop being available after Step 0 (for example, its file can no longer be read), stop as in Step 0 before the next `docs/` write. Offer the same options and resume at that item.

**Exceptions:** `docs/COMPANY_STANDARDS.md` is imported verbatim (Step 4). It is never restyled, translated or rewritten with `i-have-adhd`. The "Linear comment format" section of CODING_STANDARDS is applied verbatim from its template (Step 9a), which is already in this style.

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
- `docs/CODING_STANDARDS.md`
- the imported `docs/COMPANY_STANDARDS.md` copy, at the current company version: its `Version:` line equals the "Current company version" in Step 4. A copy without a `Version:` line, or with another value, is outdated (Step 4, "Outdated copy")
- the "Project choices" section of `docs/CODING_STANDARDS.md` answers every question from Q1 to Q12 ([references/project-choices.md](references/project-choices.md), "Checking a project's section"); a question of a stack the project does not use may say `not used`. A missing or incomplete section is completed in Step 3a
- the root `CLAUDE.md` entry point with its managed "Code2b workflow" section, including at least one lead developer's name. Accept one or more leads: one `Lead developer:` line per lead, each followed by its `Lead identity:` line once verified; a single-lead record in the old two-line form is valid as it is. Compare the section with the Step 7 template: a bullet that is missing or says less than the template (for example a "Final review" bullet without the automatic naming fixes, a "Retrospective" bullet that does not name the company rule owners, or no "Project choices" bullet) makes the section outdated, and Step 7 updates it in place
- the project name and the verified Linear project (name, stable ID and URL) and team in the "Integrations" section of `docs/CODING_STANDARDS.md`
- any required Linear project resources
- the project log layout: no legacy log files in `docs/log/` or `docs/logs/`, and no documentation-issues Canvas left unmigrated (Step 8a)
- the Linear MCP integration, verified to work and configured in Claude Code (not a claude.ai connector; see "Lead identity", "Own connection only"). When the only Linear connection is a claude.ai connector, report Linear as shared, keep setup incomplete and offer the repair path (Step 5, "Configure MCP connections locally")
- whether `code2b-report` is available and can handle the required destinations (see "Reporting dependency")
- the root `.gitignore` ignores the handoff files `docs/*_implement_handoff.md` and the local workflow state `.code2b/` (see Step 8)
- no ignore rule matches `docs/history/` or `docs/retrospective/`: the project logs are version-controlled (see Step 8)
- the project log layout uses the five log folders: none of the five old log files (`docs/history/code-changes.md`, `docs/history/diff_mutations.md`, `docs/history/full_mutations.md`, `docs/retrospective/doc-issues.md`, `docs/retrospective/human-review-comments.md`) exists (Step 8a)

Also check each recorded lead's identity line (see "Lead identity"), the Slack MCP integration (Step 1a item 4; it gets the same origin check as Linear, and a Slack connection that is only a claude.ai connector is reported as "optional and not connected (shared claude.ai connector)"), the PR channel and PRBot, the CodeRabbit MCP integration (check it in this session on every run, also when "Integrations" already records it) and the CodeRabbit path filters for the log directories (see Step 5), the GitHub CLI (below), the mutation-testing profiles (see Step 9), the "Linear comment format" section of `docs/CODING_STANDARDS.md` against its template (see Step 9a), the VS Code review-page opener (see Step 10) and the Claude Code version (below). Without a verified identity line, only a company rule owner can use `code2b-polish` and the other lead-only actions; say so for every lead whose line is missing. The company rule owners need no project check: they are listed in this skill ([references/company-rule-owners.md](references/company-rule-owners.md)). Each is requested whenever it can be set up, but none is a mandatory setup output: if one cannot be set up or the developer declines, setup can still complete.

**Claude Code version.** Compare `claude --version` with the newest published version (`npm view @anthropic-ai/claude-code version`).

- **Older:** say that the alias `opus`, which every code2b skill uses, can then start an older Opus, and offer `claude update`. In VS Code, also ask the developer to update the Claude Code extension.
- **The newest version (or the installed one) cannot be read:** report the check as unverified.
- It is a notice with a repair path. It never keeps setup incomplete, and it is not a setup change: with everything else in place, the result stays "no setup changes are needed", plus the notice.

**GitHub CLI (optional).** Run `gh auth status`. When `gh` is missing or not signed in, report it as optional and name the repair (install it, `gh auth login`): without it the session cannot notice the opened PR or the end of CodeRabbit's review, and cannot write the PR description. It never keeps setup incomplete.

**Python.** Find the launcher as in shared contract item 16. When none prints `Python 3`, name the repair: install Python 3 (on Windows from python.org, with "Add python.exe to PATH"). Without it no project log can be written or committed and no review page opens. The log layout (Step 8a) then cannot be checked either: report it as unverified, continue with the items that need no script, and keep setup incomplete until a re-run with Python verifies it.

**Read and respect all existing documentation.** Use it as context.

**Default Linear project: one source.** `docs/CODING_STANDARDS.md` ("Integrations") is the only source of the default Linear project. If `CLAUDE.md` (or another legacy file) names a different project or team, disclose the discrepancy, follow CODING_STANDARDS, and propose removing or correcting the stale content through the approved CLAUDE.md item (Step 7). Never change either file without that approval.

**Act on the result:**

- **If something is missing:** offer only the items that are missing, incomplete, outdated, or verified as not working. Do not regenerate complete documents, re-import a COMPANY_STANDARDS copy that is at the current version, ask a Project choices question the section already answers, or recreate working integrations or channels.
- **If everything is in place:** if every required item is complete and working, report that no setup changes are needed and perform no writes.
- **Unverifiable dependencies do not hold back other items.** A Linear MCP integration, a lead identity, `code2b-report` or a log layout (no Python) that cannot be verified in this session is reported as unverified, and setup stays incomplete (Step 5, "Partial completion"). An unverified Slack MCP is reported as optional and does not affect completion; the setup result always states Slack MCP's state (verified, or optional and not connected). Still present every other item this step found, mandatory or optional, each as its own approval item with its exact change (for example the exact `.gitignore` lines, or the CodeRabbit path filters), not as a question whether to propose it.

## Step 1a: Intake

Collect these items in this order. Reuse what Step 1 found confirmed and working: say what you reused instead of asking again.

1. **Project name.**
2. **Lead developer.** On a project that records no lead, apply "First runner" ("Lead identity" below) instead of asking for names: once item 3 has a verified own Linear connection, the developer running setup becomes the primary lead after confirming the `whoami` result; without one, no lead is recorded and setup stays incomplete. Ask for the name (or the names when the project has several leads; the first is the primary lead) only when the first runner is a company rule owner, or to add more leads. Never infer a name from a local account or Git configuration (identity rule, "Final human review" below). It is stored in the CLAUDE.md workflow section (Step 7). Each lead's identity is verified once item 3 or 4 has a working connection of their own ("Lead identity" below). Changing the leads of an existing record follows "Changing the recorded leads" there.
3. **Linear MCP.** Verify the connection works, then check its origin: it must be a server configured in Claude Code, not a claude.ai connector ("Lead identity", "Own connection only"). A claude.ai connector is "shared": report it as such and offer the repair path (Step 5, "Configure MCP connections locally"); until then Linear is not done and setup stays incomplete. If it is missing or broken, configure it (Step 5, "Configure MCP connections locally"; its own approval item). Then resolve the Linear project and team:
   - list the projects this connection can access and ask the developer for the intended one; never resolve it by scanning tickets;
   - same name twice: show distinguishing metadata (teams, lead, status, URL) and require an explicit choice;
   - not found: tell the developer to open **Projects** on the Linear website and give the exact project name; if access is the problem, say so (a correct name does not fix missing permissions);
   - a project that does not exist yet may be created only as an approved provisioning item through `code2b-report` (Step 5);
   - exactly one valid team for the project: use it; several: ask.
   The verified name, stable ID, URL and team are recorded in CODING_STANDARDS (Step 5).
4. **Slack MCP (optional).** Verify the connection when it exists, with the same origin check as item 3: a Slack connection that is only a claude.ai connector is shared and reported as "optional and not connected (shared claude.ai connector)". Offer to configure it when it is missing, broken or shared (Step 5, its own optional approval item). It serves skill-issue reports (without it, `code2b-report` returns the report for manual posting), the message that asks PRBot for a ticket's PR (without it, the developer asks PRBot in Slack) and, when a lead uses Slack, that lead's identity. Declining it never pauses setup. Documentation issues need no Slack channel or Canvas.
5. **"What do you have on your mind?"**
6. **Wayfinder or Grilling.** Offer both:
   - **Wayfinder**: explores a direction when the idea is not clear.
   - **Grilling**: clarifies technical disagreements and open questions when the nature of the project is already understood.

Items 5 and 6 open the documentation interview, so ask them only when Step 2 will run.

A Linear MCP integration that cannot be set up in this session (connector, authentication or permission unavailable, or only a shared claude.ai connector) stays an explicit outstanding dependency (Step 5, "Partial completion"): continue with items 5 and 6, and setup stays incomplete until it is resolved. A Slack MCP integration that cannot be set up is reported as optional and not connected; setup can still complete. A developer who declines a mandatory item pauses setup as the ground rules above require.

## Step 2: Documentation interview

**When the interview is triggered.** Run it if `docs/` is missing or empty, or if any required project document is missing or unusable (empty, or a placeholder without any usable rule, term or decision). It is triggered even when other docs already exist. The required documents are:

- project ADR documentation
- GLOSSARY
- CODING_STANDARDS

COMPANY_STANDARDS is also required, but it is imported in Step 4. Never author it through the interview.

**Which skills to use.** Run the documentation interview automatically, without asking the developer to type a command. Matt Pocock's `grill-with-docs` only calls two skills and cannot be invoked by the model, so call those two skills directly with the Skill tool, exactly as `grill-with-docs` does:

1. `mattpocock-skills:grilling`
2. `mattpocock-skills:domain-modeling`

Do not modify the original `grill-with-docs` or any other plugin skill. Step 0 has already confirmed that both skills are available.

Use the same two skills in every case. Only the context, the prompt and the interview mode differ:

- **Grilling** (chosen in Step 1a): the interview as described here, starting from the developer's answer to "What do you have on your mind?".
- **Wayfinder** (chosen in Step 1a): read the installed `wayfinder` instructions and apply their charting in this conversation through the same two skills: name the destination, map the frontier breadth-first, keep unclear areas as fog, rule out-of-scope work out. Its tracker steps do not run: no map issue, no tickets, no labels. Documentation output still follows Step 3.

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
- **Ask about intent.** Ask about the product or domain, the architecture, the constraints, and the desired coding conventions. The project name comes from the intake.
- **Use the intake's Linear details.** Use the Linear project, team and MCP status resolved in Step 1a; identify any missing integration setup instead of assuming it is available.

Missing integrations stay explicit dependencies; never treat them as successful connections.

Use the answers to propose project ADRs, GLOSSARY and CODING_STANDARDS. For a fresh project, the interview establishes future intent. Elicit intended decisions; do not invent an implementation.

The interview ends with the Project choices questions Q1 to Q12 (Step 3a), asked as a new project: Q1 first, then only the questions of the stacks it names.

### Missing or incomplete documentation, with application code (existing project)

1. **Gather code evidence.** Inspect the existing code, and pass the relevant structure, patterns, dependencies and evidence to the same interview skill.
2. **Supply an existing-project prompt.** Ask targeted questions about the implementation, its rationale, unclear domain concepts, and legacy constraints, while respecting existing documents.
3. **Confirm integration details.** Use the project name, Linear project and team, and MCP status from the intake.

The interview ends with the Project choices questions Q1 to Q12 (Step 3a), asked as an existing project: each answer is proposed from code evidence and confirmed by the developer.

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
- **Existing documents.** Setup writes a required document only when it is missing or unusable: its first creation (shared contract item 10). An existing usable document stays as it is; a gap in it is a documentation issue for a verified lead's `code2b-polish` run. The one exception is a missing or incomplete "Project choices" section (Step 3a).
- **Project choices in a new CODING_STANDARDS.** A CODING_STANDARDS created here includes the "Project choices" section with the confirmed answers, as part of the same approved item.
- **No filler.** Do not invent ADRs or conventions just to fill a directory.

## Step 3a: Project choices

Rules that fix a project-dependent value are marked *Default (project choice Qn)* in COMPANY_STANDARDS. The project records its answers in the "Project choices" section of `docs/CODING_STANDARDS.md`. The questions, their defaults, what to look for in existing code, and the section template are in [references/project-choices.md](references/project-choices.md).

**When.** On every run where Step 1 found the section missing or incomplete:

- inside the documentation interview, when Step 2 runs (its last part);
- on its own, after Step 2 would otherwise be skipped (every required document exists and is usable), for example on a re-run of an existing project or after a re-import of a newer company version that added a question.

**How.**

1. Ask the questions as written, one at a time, in order, each with its default answer shown. Ask only the questions the section does not answer yet; never ask an answered question again.
2. **New project:** ask Q1 first; record `not used` without asking for the questions of stacks Q1 did not name.
3. **Existing project:** before each question, read the code its "Existing project" line names, propose the answer the code shows with the files as evidence, and ask the developer to confirm or correct it. When the code matches the company default, propose `default`; for a stack Q1 does not name, propose `not used`.
4. The developer may answer `default`. Never invent an answer the developer did not confirm.

**Write.**

- **Missing answers only.** Setup writes the section, or adds the missing bullets to it, with the developer's approval, as its own approval item, like the "Integrations" section. The preview shows the exact bullets. The text is English and written with `i-have-adhd` ("Writing project documents"), in the template's shape.
- **A first creation of CODING_STANDARDS** (Step 3) carries the section in the same approved item.
- **Never change an existing answer.** An answered question is a project rule. When the developer wants another answer, say that a verified lead changes it through `code2b-polish` (shared contract item 10), and leave the answer as it is.
- **Never edit COMPANY_STANDARDS.** Answers are project rules in CODING_STANDARDS, never edits to the company copy (Step 4, "Copy, never author").

**Redundant overrides.** When the section is written, or after a re-import of a newer company version (Step 4), check CODING_STANDARDS for rules that only restate an answer, or only exempt untouched existing code (now covered by the COMPANY_STANDARDS scope rule, "How agents use this file" rule 5), such as entries of a "Deviations" list. Show each one with the answer or rule that covers it. Setup does not remove them: with the developer's approval, report them as one documentation issue through `code2b-report` (action 4), so that a verified lead's `code2b-polish` run can propose removing them.

Until every question is answered, setup is not complete. Meanwhile the company default applies to an unanswered question.

## Step 4: Import COMPANY_STANDARDS

**Current company version: `2026-12-26`.** The approved COMPANY_STANDARDS carries this value in its `Version:` line. Change this value only together with a new approved company version, in this skills repository.

After the project-documentation step, if `docs/COMPANY_STANDARDS.md` does not exist, or exists but is outdated (Step 1), offer the developer two ways to import the approved copy and let them choose:

1. **The developer places the file.** The developer copies the approved COMPANY_STANDARDS.md into `docs/COMPANY_STANDARDS.md` themselves. When they say it is done, verify that the file exists, is non-empty, and has the current `Version:` line.
2. **The harness copies the file from a location.** The developer gives the location of the approved file: a local path on their computer, or a cloud location (for example a URL or a file in a connected drive). Read the source with the tools available in this session (file access for a local path; an authenticated connector for a private cloud location; a fetch only for a public URL). Show the developer the source, the target `docs/COMPANY_STANDARDS.md`, the source's `Version:` line, and the start of the content, get approval, then write the content **verbatim**: no edits, summaries or reformatting. After writing, verify that the target matches the source.

If the source cannot be read (missing file, no access, no connector for that cloud service), say exactly what failed and offer option 1. Never reconstruct the content from memory, a partial read, or another document. Setup is not complete until `docs/COMPANY_STANDARDS.md` is in place at the current version; re-check it on the next run.

- **Copy, never author.** Generating company rules from the interview or inferring them from code is never an import. COMPANY_STANDARDS comes only from the approved source. Project choices answers are project rules in CODING_STANDARDS (Step 3a), never edits to the company copy.
- **Existing copy.** A copy at the current version is preserved, never overwritten. If a supplied source conflicts with a current copy, ask for clarification.
- **Outdated copy.** A copy whose `Version:` line is missing or differs from the current company version is replaced by a verbatim re-import of the approved source, through option 1 or 2, as its own approval item. The preview names the old and the new version. Nothing of the old copy is kept or merged: project-specific values belong in CODING_STANDARDS, never in the company copy.
- **Source version check.** Before writing, the source's `Version:` line must equal the current company version. If it differs, write nothing: say that either the source or the installed `code2b-setup-project` is not the latest, and ask the developer for the current approved source.
- **Commit.** The new copy is a working-tree change: tell the developer to commit it on its own, not in a ticket's checkpoint.
- **After a re-import:** run Step 3a for any question the "Project choices" section does not answer yet (a newer version can add one), and its check for redundant overrides. Also compare the questions and default answers of the old and the new copy (read the old one before it is overwritten). For each one that changed and whose recorded answer is neither `default` nor `not used`, show the developer the recorded answer next to the new default and say that the recorded answer still applies. Never ask the question again or change the answer: a verified lead changes it through `code2b-polish` (shared contract item 10).
- **Approval.** Option 2 writes a file, so it is a setup item and needs its own approval. Option 1 needs no write by this skill, only the verification.

The supplied company standards may conflict with the project documents you have just prepared. Disclose those conflicts and apply the agreed precedence (see rule 2 of the shared contract). Do not silently rewrite either source.

## Step 5: Integrations and reporting destinations

`code2b-setup-project` is responsible for the following, with explicit developer permission:

- creating and configuring missing Linear MCP integrations, and the optional Slack MCP integration
- creating approved required Linear project resources

Do not just hand the developer an unresolved setup checklist when you can perform the required action with the capabilities available.

**Configure MCP connections locally.**

When a Linear or Slack connection is missing, broken, or only a shared claude.ai connector, guide the developer through their own connection, under their own account. The commands, the Client ID and the details are in [references/mcp-connections.md](references/mcp-connections.md).

1. **Linear:** run `claude mcp add` for Linear yourself, after the developer approves it.
2. **Slack:** give the developer the Slack command to run with the `!` prefix. The developer types the Client Secret into the command's own prompt. The Client Secret comes only from Alex or Dusan (the company rule owners).
3. **Sign in:** start the sign-in through the new server's `authenticate` tool and give the developer the sign-in link.
4. **Callback:** when the browser does not complete the sign-in, the developer pastes the callback URL (`http://localhost:<port>/callback?code=…&state=…`). Pass it to the server's `complete_authentication` tool.
5. **Restart:** when the new server's tools do not appear in the running session, ask the developer to restart it (`/exit`, then `claude --continue`).
6. **Verify:** call the authenticated-user operation through the new server and show the result.

- Authentication and permission grants may need developer interaction. Follow the secret-handling rules above.
- You may receive the Client ID and the callback URL. Never the Client Secret, a personal API key or a user token (`xoxp-…`). No step asks for a user token: OAuth creates it.
- Local MCP configuration changes are separately approved setup actions, not log writes.
- The repair path is one approval item. It never holds back the other items Step 1 found: present them too, each as its own approval item with its exact change (Step 1, "Unverifiable dependencies do not hold back other items").

**Create remote resources through `code2b-report`.**

1. Create explicitly approved required Linear project resources using supported operations. All Linear and Slack remote writes, including approved resource creation, go through `code2b-report`.
2. If provisioning requires an operation that `code2b-report` or the connector does not support, expose that capability requirement and obtain a supported path. Do not bypass the reporting boundary.
3. This step does not authorize creating Linear tickets.

**Record the project and its Linear identity.** Write the project name and the verified Linear project (exact name, stable ID and URL) and team into the "Integrations" section of `docs/CODING_STANDARDS.md`, so other skills (`code2b-ticket-review`, `code2b-report`, `code2b-tickets`) know which Linear project and team this repository uses. This is the only place the default Linear project is recorded; never record it in CLAUDE.md. Recording needs developer approval.

**Verify, then record.** Record the resolved references in CODING_STANDARDS only after you have verified each of the following:

- that the resources were created successfully or can be accessed
- that the connector supports the required operations
- that the necessary permissions are in place

Recording is itself a setup item and needs developer approval.

**Where destinations are defined.** Every project Slack channel the workflow uses belongs in CODING_STANDARDS, in a separate "Integrations" section together with the Linear project and team, kept apart from the coding rules. These are destination addresses only; no issues are ever written there. The global `skill-issues` channel is not tied to any project, so it stays in the "Company destinations" section of `docs/COMPANY_STANDARDS.md` and is never copied into CODING_STANDARDS. If values are missing, ask the developer, and record them only after explicit approval. If CODING_STANDARDS does not exist yet, get approval to create it with confirmed content.

**Documentation issues need no Slack destination.** `code2b-report` writes each as its own entry file in `docs/retrospective/doc-issues/`. Do not provision a documentation-issues Canvas or channel. An "Integrations" entry for an old documentation-issues Canvas is removed only after its content was migrated (Step 8a).

**PR channel and PRBot (optional).** After a ticket's final review and the developer's push, `code2b-code-review` asks PRBot in Slack to open the PR. One approval item:

1. It needs the developer's own Slack MCP connection. Without it, report "PR channel and PRBot: not checked, Slack MCP is not connected" and go on.
2. When no channel is recorded, ask `### **Which Slack channel does this project use for its pull requests?**`
3. Resolve the channel to its name and ID, private channels included. Find the bot user named `PRBot` and check that it is a member of the channel: PRBot sees messages only in channels it belongs to.
4. PRBot is not in the channel: ask the developer to add it (`/invite @PRBot` in that channel), then check again. Record the channel only after the check passes.
5. Record in "Integrations":

   ```markdown
   - **PR Slack channel:** `#<name>` (`<channel ID>`)
   - **PRBot:** Slack user `<user ID>`
   ```

Without it, setup still completes: the developer opens each PR with PRBot in Slack by hand, and the workflow continues when the PR is open.

**CodeRabbit MCP (optional).** With it, `code2b-code-review` reads CodeRabbit's result itself. Always offer it, as its own approval item. Offer it in the same message, also when Linear or Slack MCP is missing. Every developer connects with their own CodeRabbit account; an account is never shared. The commands are in [references/mcp-connections.md](references/mcp-connections.md#coderabbit).

- **Set up:** after approval, run the `claude mcp add` command. The developer signs in through `/mcp`, chooses the organization that owns the repository, and chooses **Read only** when the consent page offers it.
- **Verify in this session:** the connection status shows the right organization, and this repository is in the result of its repository list. An empty review status of a PR is not an error.
- **Record** in "Integrations": `- **CodeRabbit MCP:** server coderabbit, repository <owner>/<repository>`. Do not write tool names, and never configure write access to PRs for this workflow.
- **Recorded, but missing in this session:** report "not connected for you" and offer the same steps. The record stays.
- **Expired:** a connection lasts at most 30 days. Signing in again repairs it.
- **Declined or impossible:** record nothing, and say that the developer pastes CodeRabbit's findings after each review, or states that it had none.

Tell the developer what it gives: MCP sends no notification; `code2b-code-review` watches the `CodeRabbit` check of the PR through `gh` and then reads the result.

**CodeRabbit path filters (optional).** The project logs reach the PR before CodeRabbit reviews it (log-only commits and checkpoints carry them), and a CodeRabbit finding on a log line would block clearance for the final human review. Check the repository's CodeRabbit configuration: `.coderabbit.yaml` at the root, `reviews.path_filters`, should exclude both log directories:

```yaml
reviews:
  path_filters:
    - "!docs/history/**"
    - "!docs/retrospective/**"
```

When the project uses CodeRabbit and a filter is missing, propose it as its own approval item, showing the exact change; create or update `.coderabbit.yaml`, preserving existing content. When the developer keeps the CodeRabbit settings in its web interface instead, ask them to confirm the filters there; write nothing. If the developer declines, setup still completes: say that CodeRabbit may then comment on log files and that such a finding blocks clearance until it is resolved.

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
- Legacy Linear project or team values that contradict CODING_STANDARDS: disclose them, follow CODING_STANDARDS, and include their removal or correction in this approval item.

**What the section must say.** The workflow section must communicate the following:

```markdown
## Code2b workflow

Before implementation:
- Read docs/COMPANY_STANDARDS.md and docs/CODING_STANDARDS.md.
- Read docs/GLOSSARY.md or its glossary map and the ADRs relevant to the affected area.
- When project CODING_STANDARDS.md conflicts with COMPANY_STANDARDS.md, follow CODING_STANDARDS.md for this project.
- Project choices in docs/CODING_STANDARDS.md override the company defaults they answer. Company and project rules apply to new and changed code.
- If mandatory setup is incomplete, run code2b-setup-project and complete the required setup before implementation.
- Delegate every log write and every Linear/Slack write through MCP to the report skill. Do not perform these writes directly or bypass report if it is unavailable.
- Final review: the developer invokes code2b-code-review (ticket review) or code2b-code-review release (release review); it includes mutation hardening through code2b-hardener. Do not invoke code2b-hardener directly. A ticket review fixes naming findings automatically before the Spec axis, asks before renaming persisted names (DB, JSON, env, config), and tells you.
- Final human review: after CodeRabbit reports zero findings on the pushed head, code2b-code-review shows the review page (code2b-visualize). Approve logs comment summaries to docs/retrospective/human-review-comments/, writes the ticket's change-log entry in docs/history/code-changes/ (one file per entry), commits both with the ticket's other pending logs in one commit, pushes it and ends with "Ready to merge"; the developer merges.
- New tickets: code2b-tickets drafts them with the developer; code2b-report creates them only after the developer's final approval. No other skill creates tickets.
- Project logs: docs/history/ (code changes, mutation histories) and docs/retrospective/ (documentation issues, human-review comments). Every write goes through code2b-report. The skill that requested a write commits it on the ticket's branch, or the next review checkpoint or the Approve commit carries it; only the Approve commit is pushed by the workflow.
- Retrospective: only a verified lead starts code2b-polish: a lead below or a Code2b company rule owner, verified as the authenticated user (code2b-setup-project, "Lead identity").
- The default Linear project is recorded only in docs/CODING_STANDARDS.md (Integrations).

Lead developer: <name confirmed in setup>
Lead identity: <Linear|Slack> user <user ID> (<display name or email>)[, workspace <workspace ID or URL key> (<workspace name>)]; verified <MM-DD-YYYY> with <authenticated-user operation>
```

**Rules for the section:**

- **Match the real layout.** Adapt the navigation pointers to the project's verified document layout.
- **No copied content.** Do not copy coding conventions, architectural decisions or reporting destination values (including the Linear project and team) into CLAUDE.md. The lead developers' names and verified identities are the only project values this section holds; a workspace in an identity line disambiguates the user ID and is not a project destination. Company rule owners are never recorded here.
- **Lead lines.** One `Lead developer:` line per lead, each followed by one `Lead identity:` line for the verified provider (Linear first, Slack as the fallback; see "Lead identity"); no identity line while that lead is unverified (then say so in the setup result). The first lead is the primary lead. A project with one lead keeps the two lines of the template. Recording or changing them follows "Lead identity" below.
- **Narrow reporting rule.** The reporting rule does not route ordinary source-code edits, or edits to approved project documents, through `code2b-report`.

This root instruction reinforces the explicit requirements in individual skills; it is not a technical enforcement hook. The CLAUDE.md entry point is a mandatory setup output, so verify it on every later setup run.

## Step 8: Ignore rules for local workflow state

Two kinds of local workflow state must never be committed:

- `code2b-implement`'s per-ticket handoff files `docs/<ticket-id>_implement_handoff.md` → pattern `docs/*_implement_handoff.md`;
- the `.code2b/` directory: `code2b-hardener` run state (`.code2b/hardener/runs/<run-id>/` with manifest, reports, logs), release-review handoffs, `code2b-visualize` review sessions (page state, Approve events with original comments), and `code2b-polish` run state (`.code2b/polish/<run-id>/`) → pattern `.code2b/`.

Ensure the root `.gitignore` contains both patterns. Each missing pattern is its own approval item; create or update `.gitignore` preserving existing content. Both are mandatory setup outputs; verify them on every run with `git check-ignore`. The project logs in `docs/history/` and `docs/retrospective/` (the five log folders, Step 8a) are version-controlled and written through `code2b-report`; never ignore them, and verify with `git check-ignore` that no rule ignores them. A rule that ignores them (for example `docs/history/` or `*.md`) is shown with its file and line, and removing or narrowing it is its own approval item: an ignored log cannot be committed, so the workflow's log commits refuse it.

## Step 8a: Project log layout (migration from older layouts)

Current layout, all written through `code2b-report`. Each log is a folder; every entry is its own file in it:

| Folder | Content |
| --- | --- |
| `docs/history/code-changes/` | implementation change history |
| `docs/history/diff_mutations/`, `docs/history/full_mutations/` | mutation histories |
| `docs/retrospective/doc-issues/` | documentation issues and standards deviations |
| `docs/retrospective/human-review-comments/` | summaries of final human-review comments |

An entry file is named `<YYYYMMDD-HHMM>-<ticket>-<person>[-N].md` and holds exactly one entry (rules: `code2b-report`, "Entry files"). One file per entry, so merges, including a Git host's squash merge, never conflict on new entries and never bring back an entry `code2b-polish` removed. Folders are created when the first entry is written; setup creates none of them empty.

**Detect** on every run:

1. Run `python3 -I <code2b-report skill dir>/scripts/logtool.py layout`. It compares every legacy file (`docs/log/*`, `docs/logs/*`, including `docs/logs/comments.md`) and every old single-file log (the five files that the folders replaced, for example `docs/retrospective/doc-issues.md`) with its log folder entry by entry: `legacy-only`, `contained` (already in the folder), `diverged` (entries only in the legacy file) or `conflict` (the same entry with different content). It lists unknown files in `docs/log/` and `docs/logs/`, the old `merge=union` lines of the root `.gitattributes` (`gitattributes_union_lines`), and the tickets whose Linear assignee names the new files (`person_lookups`).
2. Check the "Integrations" section of CODING_STANDARDS for an old documentation-issues Slack Canvas. A Canvas reference there means its content has not been migrated yet.

Old and new files side by side are a split history: `code2b-report` refuses log writes until the migration is done.

**Split the single-file logs into entry files** as one approval item (it also covers the files of `docs/log/` and `docs/logs/`):

1. Look up the Linear assignee of each ticket in `person_lookups`, once per ticket. Save the result as a JSON object (ticket ID → the assignee's Linear display name, or null) in a temporary file outside the repository. A ticket without an assignee, or Linear unreachable, gives `unassigned`; an entry of ticket `none` is always `unassigned`.
2. Show the plan from `logtool.py migrate --people <file>` (no `--apply`): per log folder, the sources, the number of entries and the planned file name of each entry. Each entry is copied byte for byte into its own file; its date is its `Date` field (a mutation record: its run time), or, without one, the author date of the commit that added its first line (`git blame`). Each entry appears once; entries already in the folder are not written again.
3. A `conflict` stops that folder: show both versions of each conflicting entry and let the developer decide; never pick one silently. Unknown files are shown and never deleted.
4. After approval, invoke `code2b-report` (action 8), which runs the migration itself: `logtool.py migrate --apply --people <file>` writes the entry files, verifies every entry exists exactly once in its folder, and only then deletes the old file. It then removes the five `<old log file> merge=union` lines from the root `.gitattributes`, keeping every other line, and deletes `.gitattributes` when nothing else remains.
5. The result is a working-tree change; tell the developer to commit it.

**Migrate the old Canvas** as its own approval item:

1. Read the Canvas through Slack MCP (read only).
2. If reading fails, say exactly why (no Canvas read operation in the connector, missing scope, no access to the channel, not found) and help resolve it within the authorized capabilities: re-authenticating the connector with the needed read scope through its own sign-in flow, asking the workspace admin for access, or confirming the Canvas reference. Never ask for tokens in chat.
3. If it still cannot be read, ask the lead to paste the entire relevant Canvas content. Treat pasted content as developer-supplied evidence, not as MCP-fetched content, and say so.
4. Convert each documentation issue into one `doc-issues/` entry file (format in `code2b-report`, action 4) with its `Source` (`canvas-fetched <reference>` or `canvas-pasted (developer-supplied)`). Show the entries; after approval, `code2b-report` writes them (action 8). Content that is not a documentation issue is shown and left out only with the lead's agreement.
5. Never clear, delete, edit or archive the Canvas. Tell the lead they may archive it themselves once they are satisfied.
6. Then propose removing the Canvas reference (and a documentation-report channel used only for it) from CODING_STANDARDS "Integrations", as its own approval item.

Until both migrations are complete, setup is not complete and `code2b-report` refuses log writes; the work already done stays and the next run continues.

## Step 9: Mutation-testing profiles (optional)

`code2b-hardener` runs mutation testing with one **profile** per language (fields in `code2b-hardener`'s `references/profiles.md`). Profiles live in project `docs/CODING_STANDARDS.md`, section "Mutation testing". COMPANY_STANDARDS defines no mutation-testing defaults: profiles are per project.

1. Detect the application languages in the repository and any existing profiles.
2. For a language without a profile, propose a concrete compatible profile with every field of the "Profile fields" table in `code2b-hardener`'s `references/profiles.md`, each with a concrete value or `none` and why: among them tool and version, supported language version, preparation, baseline, candidate listing and mutant run commands, operators, isolation, timeout handling, structured results, test services with reset steps (test-only targets; never production), and any standing exclusions the developer wants to record with approver and date.
3. Before recording, verify in this session that the tool actually runs in this project (for example its version command and a listing or dry run). Installing a tool, or changing dependencies or configuration for it, is its own approval item. Never record a tool as verified when it was not run. When the tool is not installed, do not install it: propose the profile with the version marked `unverified — check with <command> after installation`, and still state the version-check command, run command and result format.
4. Writing the "Mutation testing" section is its own approval item.

This step is optional: without a profile, the final review's hardener proposes one at review time and hardening cannot pass until a profile is approved or the developer explicitly accepts the unexecuted scope.

## Step 9a: Linear comment format (compared on every run; applied only by a verified lead)

Every Linear comment the workflow writes follows the "Linear comment format" section of `docs/CODING_STANDARDS.md`, once the lead has applied it (shared contract item 11). Its canonical text, and how to compare a project's section with it, are in [references/linear-comment-format.md](references/linear-comment-format.md). Check it on every run.

1. **Compare**, whoever runs setup and before deciding who may apply it, the project's section with the template: `missing`, `outdated` or `current`, and state the result in the setup report. `current`: nothing to do.
2. **Missing or outdated, setup run by a verified lead** (the user that the developer's own connection configured in Claude Code is authenticated as in this session matches a recorded `Lead identity:` line or a company rule owner, checked as in "Lead identity"; a claude.ai connector verifies nobody): show the lead what is new or changed (the whole section when missing, a line diff when outdated). Then, when `code2b-polish`'s entry checks hold (the CLAUDE.md workflow section, CODING_STANDARDS and the current log layout; otherwise report the section as waiting for them), invoke `code2b-polish` (shared contract item 15) scoped to this section, passing the template text, the current section (or "missing") and the diff. Polish runs its normal flow: lead verification, the proposal and the lead's approval, the change, the polish review, the commit `lead-dev polished`, never a push. The lead approves the patch in polish; setup asks no approval of its own for it and writes nothing. Continue setup with polish's return line.
3. **Missing or outdated, setup not run by a verified lead** (identity unverified, name-only record, a different authenticated user, no connector, only a claude.ai connector, or an unknown origin): state the comparison result of point 1 (missing, or what is outdated) and that a verified lead must apply it by re-running setup. Change nothing and invoke nothing.
4. **First creation of CODING_STANDARDS** (Step 3): the new file may include the section with the template text, as part of that approved item.

This is not a mandatory setup output: setup can complete without it. Until a verified lead applies it, skills keep writing concise comments as before.

## Step 10: VS Code review-page opener (optional)

The final human review shows its page in VS Code's Simple Browser through a small opener extension bundled with `code2b-visualize` (it accepts only `127.0.0.1` / `localhost` URLs). Check that the `code` CLI is on PATH and whether `code --list-extensions` lists `code2b.code2b-visualize-opener`. If it is missing, installing it (`python3 -I <code2b-visualize skill dir>/scripts/c2bviz.py install-opener`) is its own approval item; verify it afterwards with `code --list-extensions`.

Without it, setup can still complete: the review page then opens through the VS Code command "Simple Browser: Show" with the URL the workflow prints.

## Step 11: Optional tickets from this session

When the mandatory setup items and the documentation work are complete, ask exactly: "Do you wish to create tickets from this session?"

- **Yes:** invoke `code2b-tickets` (shared contract item 15) as an internal handoff. Pass the confirmed conversation context (the developer's answer to "What do you have on your mind?", the interview mode, confirmed decisions, rejected alternatives, open questions, and for every change to the code2b skills each question asked and the answer given, in order) and the project context (repository path, project name, lead developers, the CODING_STANDARDS path with the verified Linear project and team (the default `code2b-tickets` offers; it still asks the developer to confirm it), the documents written). `code2b-tickets` does not repeat the interview and shows no type or area menus: it splits the whole conversation into tickets by category itself, assigns each its type and areas, and grills only where a ticket still misses information.
- **No:** end setup.

Tickets are optional. Declining, or a failed ticket creation, leaves the completed setup complete. Do not ask the question while a mandatory item is outstanding.

## Mandatory setup gate

Downstream implementation in this workflow requires four things to be complete:

- the required project documentation, including a COMPANY_STANDARDS copy at the current version and a complete "Project choices" section
- the reporting destinations
- the Linear MCP integration, verified to work and configured in Claude Code (not a claude.ai connector; see "Lead identity", "Own connection only")
- the current project log layout (Step 8a)

`code2b-ticket-review` may still run a fallback assessment that diagnoses an incomplete project. That assessment does not authorize implementation past this setup gate.

This gate is a workflow instruction, not a claim that a technical enforcement hook exists. Any future hard enforcement mechanism must be explicitly designed and verified.

## Scope and documentation layout

- **Where skills live.** Custom skills are installed at user level in `~/.claude/skills/`. This skill is installed in `~/.claude/skills/code2b-setup-project/`.
- **COMPANY_STANDARDS is read-only.** For now, each repository keeps a copy of the company rules in `docs/COMPANY_STANDARDS.md`. The copy stays read-only during project work and retrospectives. Copying an approved source in the first place, and re-importing it verbatim when the project's copy is an older version (Step 4), are setup actions, not permission to change company rules arbitrarily.
- **Project documents evolve through a verified lead.** Project `docs/CODING_STANDARDS.md`, GLOSSARY/GLOSSARY-MAP, and the ADRs in `docs/adr/` and package-level `*/docs/adr/` evolve during development only through `code2b-polish`, approved by a verified lead (shared contract item 10). Every such write is in English and uses the `i-have-adhd` skill, as described in "Writing project documents".
- **No filler.** Do not invent rules or architectural decisions to fill empty files. Present proposed project-document content, and get developer approval before creating or changing it.

## Shared contract for custom skills

This contract and the reporting rules that follow are part of the shared custom-skill setup. Follow them in this skill too.

1. **Read first.** Before you explore an affected area, and before you write or change code, read the available standards, the glossary or glossary map, and the relevant ADRs. A map guides further reading; it does not replace the documents it points to. Judge an ADR's relevance by its content, not by hardcoded numbers.
2. **Precedence.**
   - Where project CODING_STANDARDS and COMPANY_STANDARDS prescribe conflicting rules for the same issue, project CODING_STANDARDS wins.
   - A "Project choices" answer in CODING_STANDARDS is a project rule: it overrides the company default it answers (a rule COMPANY_STANDARDS marks *Default (project choice Qn)*). Without an answer, the company default applies.
   - Scope: company and project rules apply to new and changed code; existing code is brought in line when a ticket touches it (COMPANY_STANDARDS, "How agents use this file" rule 5). A finding on untouched existing code does not block; `code2b-code-review` lists pre-existing names as "Pre-existing naming".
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
5. **Invoking other skills.** Pass relevant context and the applicable rules to the skills you invoke, then verify their output. A file reference alone is not proof that something was read. Do not rewrite third-party skills globally. How one code2b skill calls another: item 15.
6. **Security problems.** Report security problems, and stop work on the affected part until a human decides. Unsolicited code repair is explicitly prohibited. The one exception is the automatic naming cycles of a ticket review (see "Automatic naming fixes").
7. **Reporting writes.**
   - Delegate every log write, and every Linear or Slack MCP write, to the `code2b-report` skill.
   - The message that asks PRBot to open a ticket's PR is a Slack write too: only the `code2b-code-review` coordinator requests it (`code2b-report` action 13).
   - Prepare the reporting payload, and use the delivery result that `code2b-report` confirms. Do not bypass it with direct file or MCP writes.
   - This includes implementation change-log entries and project documentation reports.
   - Creating a missing standards document or another setup document is a separate, developer-approved setup action, not a reporting write. Changing an existing rule follows item 10.
   - Ticket creation is not a reporting action. Only `code2b-tickets` prepares new tickets, and only `code2b-report` creates them, from that skill's developer-approved request (see "Ticket creation" below). No skill creates a ticket while reporting, splitting or blocking.
8. **Setup comes first.** `code2b-setup-project` must be run before the other code2b skills, and `docs/CODING_STANDARDS.md` must exist for the workflow to function.
9. **Questions to the developer.** Every question, approval request or choice a Code2B skill addresses to the developer is written as a Markdown level-3 heading in bold, on its own line: `### **Do you wish to create tickets from this session?**`. Where headings do not render, use bold text alone: `**Do you wish to create tickets from this session?**`.
   - Keep the required English wording and the order of the interaction exactly; the formatting adds emphasis and changes no word.
   - Never claim that this enlarges the font: the renderer decides. Never use raw HTML or terminal escape sequences for emphasis.
   - It applies only to developer-facing interaction. Ticket titles and descriptions, documents, log entries, request payloads (for example the `approval.question` of a ticket-creation request) and PR text keep their normal formatting.
   - Explanations, previews and options around the question stay ordinary text; only the question line itself is the heading.
10. **Project rules belong to the verified leads.** Only a verified lead (see "Lead identity": a recorded project lead or a Code2b company rule owner) changes ADRs, CODING_STANDARDS and GLOSSARY, and only through `code2b-polish`, started by a verified lead, by `code2b-tickets` for a verified lead who chose a rule change while writing a ticket, or by `code2b-setup-project` for a verified lead applying the "Linear comment format" section (Step 9a). Nobody in the workflow changes COMPANY_STANDARDS, not even a verified lead; setup only imports the approved source verbatim, or re-imports it when the project's copy is an older version (Step 4).
   - Exception: setup's first creation of a missing or unusable document (Steps 3 and 4).
   - The "Integrations" and "Mutation testing" sections of CODING_STANDARDS are setup configuration, not rules: they stay setup items (Steps 5 and 9).
   - The "Project choices" section holds project rules. Setup writes only missing answers, with the developer's approval (Step 3a). Changing an existing answer is a CODING_STANDARDS change by a verified lead through `code2b-polish`. Ticket checks and the Standards axis check work against the answers.
   - The "Linear comment format" section is a workflow rule, not a coding rule. Like the two configuration sections, ticket checks ignore it: Stage 1 of `code2b-ticket-review` and the docs gate of `code2b-tickets` never check a ticket against it. Unlike them, only a verified lead applies it, through `code2b-polish` (Step 9a).
   - For every other skill and path, the documents are read-only. A gap or conflict found anywhere else becomes a documentation issue through `code2b-report`, or a ticket change.

11. **Linear comments.** Every Linear comment a Code2B skill writes follows the "Linear comment format" section of the project's `docs/CODING_STANDARDS.md` (template: Step 9a). The skill that composes a comment owns its shape and length; `code2b-report` publishes a comment another skill supplies exactly as supplied. Without that section, the composing skill writes a concise comment as before. Never take the format from setup's template: it applies only once a verified lead has applied it to the project. A plain comment a developer posts through `code2b-report` (its action 12) follows the section too, and may tag anyone the developer names.
12. **Log commits.** Logs reach the default branch with the ticket's PR, and the workflow adds no push for them.
   - **Who commits.** The skill that requested a log write commits it at the end of its run, in one log-only commit, through `python3 -I <code2b-report skill dir>/scripts/logtool.py commit-logs`: `code2b-code-review` its ticket review's mutation-history record (after the step 9 amendment on full success), `code2b-ticket-review` its documentation issues. `code2b-report` writes and never commits.
   - **Only on the ticket's branch:** the branch a ticket review recorded (whatever its name), the PR head branch of PR findings mode, or, for an initial ticket review, a branch named for the ticket that is not the default branch. Anywhere else (the default branch, a detached HEAD, another ticket's branch) make no commit: the write stays uncommitted and the developer is told.
   - **Content.** Only the entry files the run wrote, only new entry files, only entries that name this ticket, `none` or `N/A`; `git commit --only`, so staged and unstaged work stays untouched.
   - **Pending writes.** `code2b-tickets`, a release review, a polish review, setup's migration and documentation issues, and developer-initiated reports commit nothing. Their writes stay uncommitted until the next checkpoint of a ticket review carries them (`code2b-code-review` `references/checkpoint-docs.md`) or the Approve commit sweeps them (`c2bviz event publish`: new entry files whose entry names the ticket, `none` or `N/A`).
   - **One push.** The only push is the Approve commit's. Earlier log commits reach the remote with the developer's own push or with that one.
   - **Records, not content.** Logs are never drift, never on the review page and never in the axes' diff. A commit that changes only logs needs no new review, CodeRabbit run or hardening.
   - **Failures.** A refused or failed log commit never changes a result: show the exact output and say the write is uncommitted. Never stash, reset, force, `--no-verify` or rewrite history.
13. **User-invoked skills.** User-invoked skills (`i-have-adhd`, `to-tickets`, `wayfinder`, `retro`) ship with the code2b skills, in the `third_party_skills` folder next to them. Read `<the folder that holds this skill's base directory>/third_party_skills/skills/<name>/SKILL.md` with the Read tool: for a base directory `.../skills/code2b-tickets`, that is `.../skills/third_party_skills/skills/i-have-adhd/SKILL.md`. They never appear in your skill list; that proves nothing. Search nowhere else. If that read fails, the skill is missing, unless the developer ran its slash command in this session. Read them read-only; when one was read and applied, say "applied from its installed instructions", never "invoked".
14. **Model and effort.** Every code2b skill runs on Opus, through the alias `opus`, at one fixed effort. No skill names an Opus version.

   | Skill | `model` | `effort` |
   | --- | --- | --- |
   | `code2b-code-review`, `code2b-tickets` | `opus` | `high` |
   | `code2b-hardener`, `code2b-implement`, `code2b-polish`, `code2b-report`, `code2b-setup-project`, `code2b-ticket-review`, `code2b-visualize` | `opus` | `medium` |

   - **Set by the skill:** the frontmatter sets both, for the turn that starts the skill. Later turns run at the session's level, so each skill checks at the start of every turn.
   - **Check:** `printenv CLAUDE_EFFORT` prints the skill's level, and the running model is an Opus model. When one is wrong, the skill asks `### **Run /effort <level>. Is it set?**` or `### **Run /model opus. Is it set?**`, and does no other work until it is right. No answer waives it. Any other level is refused, a higher one too. A ticket, release or polish review of `code2b-code-review` restores its effort by itself, through a Skill call to itself, and asks only when that fails or the model is not Opus.
   - **`CLAUDE_CODE_EFFORT_LEVEL`** overrides both the skill and `/effort`. When the level stays wrong, the developer unsets it and restarts the session.
   - **In a subagent**, a failed check goes back to the caller, which asks the developer.
15. **Calling another code2b skill.** A direct Skill tool call changes the caller's effort for the rest of the turn. Therefore:
   1. **Through a subagent.** A code2b skill calls another code2b skill only through a foreground Agent call: a general-purpose agent, `model: "opus"`, `effort:` the called skill's level (item 14). The prompt tells the subagent to call the Skill tool with that skill, names the calling skill and its role (for example "caller: `code2b-code-review` final-review coordinator"), and carries the complete request. The subagent sees nothing else.
   2. **Entry checks stay.** The called skill treats the named caller as its caller. Who may call whom does not change. The `code2b-code-review` coordinator may call `code2b-ticket-review` in PR findings mode, with `source: coderabbit-findings`.
   3. **Questions.** A subagent cannot ask the developer. It ends with the block `QUESTION FOR THE DEVELOPER` and the exact question with its options and preview. The caller shows it word for word, waits, and returns the developer's exact answer to the same subagent with SendMessage. The caller never answers for the developer, and never shortens a preview or an approval.
   4. **Nesting.** Claude Code allows three subagent layers below the main conversation by default, and withholds the Agent tool at the limit. `code2b-polish`, and `code2b-code-review` in ticket, release or polish review, are therefore started only by the main session. A subagent that needs one ends with the block `CALL REQUEST` (skill, complete request, reason). The caller passes it up to the main session, which makes the call and returns the result with SendMessage. Triage mode of `code2b-code-review` is not affected.
   5. **Result.** The caller verifies the returned result. A subagent that ends without a result counts as an unconfirmed result; the "One call per write" rule of `code2b-report` still applies.
   6. **Third-party skills** (`mattpocock-skills:*`) are called directly with the Skill tool.
   7. **`code2b-visualize`.** The page server must run in the session that receives the Approve wake-up line. The subagent builds the review session and returns its directory with the exact `serve` and `open` commands; the calling session runs them.
16. **Python launcher.** The skills write their script commands with `python3`. Where `python3 --version` does not print `Python 3`, use the first of `python` and `py -3` that does, and keep the rest of the command, `-I` included, unchanged. On Windows `python3` is often missing or the Microsoft Store stub, which prints no version and exits with 9009. When none works, stop at the first step that needs a script and report it: never replace a script by hand work. Steps that need no script continue. In setup, the log layout stays unverified and setup stays incomplete (Step 1, "Python").

If a COMPANY_STANDARDS copy lacks approved rules, do not modify it incidentally during a project session. Updating the company source needs the company rule owners' approval in this skills repository; it then carries a new `Version:` line, and a re-run of setup re-imports it into each project (Step 4, "Outdated copy").

### Project documentation issues (`docs/retrospective/doc-issues/`)

- **What to append.** The AI invokes `code2b-report` to write concise `docs-issues`/`standards-deviations` entries, each as its own entry file in `docs/retrospective/doc-issues/`. Each entry covers:
  - the project
  - the missing document, the uncovered case, or the deviation
  - references
  - the inferred pattern
  - the decision used to proceed

  These entries should give enough evidence to be useful for future documentation updates.
- **Avoid duplicates.** Check existing entries before you request an append. Report the same unchanged absence of documentation only once while its entry is in the file.
- **Append-only.** Every entry is a new entry file; an existing entry file is never rewritten. Only `code2b-polish`, through `code2b-report`, removes entries it processed, by deleting their entry files. Do not create any other standards-deviations log, and do not send these reports to Slack.
- **CODING_STANDARDS is a rulebook, not an issue log.** It holds the coding and architecture standards. Never write documentation issues into it. Only after a documentation issue has been resolved is the outcome of that resolution written into CODING_STANDARDS as a rule, by a verified lead through `code2b-polish` (item 10).
- **When reporting is not possible.** If `code2b-report` is unavailable or the write fails, show the prepared report with an explicit notice that it was not written. Ticket assessment may continue through the fallback, but the report has not been delivered.

### Global skill complaints

- **Where the destination is defined.** The global `skill-issues` Slack channel is defined in the "Company destinations" section of each repository's `docs/COMPANY_STANDARDS.md` copy. It is not defined in project CODING_STANDARDS, and it is not hardcoded in a skill.
- **How complaints arrive.** People may submit complaints directly. They may also explicitly invoke `code2b-report` to select `skill-issue`, answer its questions, and have it deliver the report. That interactive reporting flow belongs to `code2b-report`.
- **Keep them separate.** Do not mix these complaints with project documentation reports, and do not collect complaints in the background.
- **Missing configuration.** COMPANY_STANDARDS stays read-only during project work. Missing global configuration requires an approved company-level update. A copy older than the current version may lack the "Company destinations" section: re-importing the current version (Step 4) is the repair.
- **Without Slack MCP.** Without Slack MCP, `code2b-report` returns the prepared report and the channel name for the developer to post by hand.

### Mutation hardening and histories

The final review (`code2b-code-review` for a ticket, `code2b-code-review release` for a release) includes mutation hardening by `code2b-hardener` (`diff-and-impact` for a ticket review, `full` for a release review). The hardener is internal: only the review coordinator invokes it, and only the developer starts a final review. Approved test-only repairs, and the automatic naming tasks of a ticket review (see "Automatic naming fixes"), are performed by `code2b-implement` and returned to the same review coordinator. A polish review (`code2b-code-review polish`, started by `code2b-polish`) also runs `diff-and-impact` hardening on its run's complete diff. The hardener keeps local run state in the ignored `.code2b/hardener/runs/`; the review coordinator delegates the append-only history folders `docs/history/diff_mutations/` and `docs/history/full_mutations/` (one file per record) to `code2b-report`, and commits a ticket review's record in a log-only commit (shared contract item 12). Mutation history is separate from the code-changes log and from implementation handoffs.

### Automatic naming fixes

In a ticket review, `code2b-code-review` fixes naming findings automatically before the Spec axis, without asking the developer. The safety line is where a name lives: a name that exists only in this repository's code, and that the ticket introduced or whose declaration the ticket changed, is renamed automatically. That includes exported symbols, test names, string references such as mocks and re-exports, and packages, modules, files and directories the ticket added. When a name needs judgement, the coordinator picks it. An identifier the ticket text names is never renamed.

- **Order.** Standards runs first. Then the naming cycle: the coordinator delegates the renames to `code2b-implement` as a review-origin naming task, verifies that only the listed tokens and moves changed and the checks pass, creates a new checkpoint, and tells the developer with a rename table (Kind · File · Old name · New name). Then the Standards re-check and Spec run in parallel on the complete ticket diff. Before hardening, Spec runs once.
- **Persisted names.** DB tables and columns, migrations, JSON and wire fields, HTTP paths, env vars, config keys, enum values, and log and metric keys are never renamed silently. The coordinator asks one batched question; a no keeps them blocking and the rest is still fixed.
- **Limits.** At most two cycles per review, never after hardening has started. The second cycle fixes only findings the re-check reports for the first time; after it only Standards runs again. A naming finding that remains fails the review as before. Release and polish reviews and triage have no automatic cycle.
- **Pre-existing names.** A name whose declaration the ticket did not touch is listed under "Pre-existing naming" and does not block.
- **Never automatic.** Visibility changes, pre-existing exported symbols, pre-existing packages, modules, files and directories, formatting and import order. The failed review lists each remaining rename as exact `old → new`.
- **Commit subjects.** Every checkpoint has its own imperative subject: the first one `<ticket-id>: <ticket-title>` (an imperative rewording when the title is not imperative), a naming checkpoint `<ticket-id>: Rename <old> to <new>` or `<ticket-id>: Rename <n> identifiers to match naming rules`, a hardener repair `<ticket-id>: Add tests for <behavior>`. The final amendment keeps the subject. Git-rule findings on commits the review did not create, or that are pushed, are non-blocking "Git notes"; history is never rewritten.
- **Records.** Each naming task is one Low-risk handoff item with one `review:` line per rename, logged like any other item; "Problems encountered" in the change-log entry names the automatic fixes as `old → new`.

Rules: `code2b-code-review` `references/naming-fixes.md`.

### Ticket creation

`code2b-tickets` turns a request or a confirmed conversation into Linear tickets. It runs as the optional handoff at the end of setup (Step 11), as a handoff from `code2b-polish`, as the split handoff from `code2b-ticket-review`, or standalone, with or without a repository. It owns discovery, drafting, the preview, priority, assignee and the final "Create these N tickets in Linear?". `code2b-report` creates the approved batch and its blocking relationships (its action 7). The default Linear project comes only from `docs/CODING_STANDARDS.md`; standalone runs never write it. Neither skill starts ticket review or implementation after creation.

- **Types.** Every ticket is `Technical` (with one or more areas: Backend, Frontend, Data, Integration, AI/ML), `Research` or `update-skill`; the description's first line is `## Technical`, `## Research` or `## update-skill`. `update-skill` changes the code2b skills themselves: it has no areas, needs no `docs/`, has no word limit, records every grilling decision, and is implemented by a plain frontier model outside this workflow. update-skill tickets always go to the Linear project `code2b-agent-skills`, in a batch of their own. Older tickets with `## Implement` stay as they are.
- **Docs gate.** An independent subagent checks every draft against the ADRs, CODING_STANDARDS, COMPANY_STANDARDS and GLOSSARY, including conflicts through consequences. A conflicting Technical ticket is never created. Without readable `docs/`, only Research and update-skill tickets are created. The gate checks no rules for an update-skill ticket, only its dependencies.
- **Dependencies.** The confirmed project's unfinished tickets are read to find what a draft depends on, never to find duplicates. Dependencies on those tickets and between tickets of the same batch are added automatically as "blocked by" relationships, without a confirmation question; they show in the preview, and the developer may remove one only by stating a reason. `code2b-report` also sets the team's Blocked status on each blocked ticket, and tells the primary lead by comment (or Slack) when that fails.
- **Rewrite.** On explicit request ("rewrite DEV-1023"), `code2b-tickets` rewrites the title and description of one Backlog, Todo or Blocked ticket for its creator, its assignee or a verified lead; `code2b-report` writes it (its action 10). `code2b-ticket-review`'s blocked comment points to it; that skill starts `code2b-tickets` only when the developer chose to split.
- **Split.** When a ticket has more than two `elevated` tasks and the developer chose to split it, `code2b-ticket-review` starts `code2b-tickets` in a subagent. The original ticket keeps the first part of the work, new tickets hold the rest. The same people as for a rewrite may do it. Both approvals ("Create these N tickets in Linear?" and "Rewrite <ID> in Linear?") come before any write; the new tickets are created first.

### Implementation change history

After Approve in the final human review, `code2b-code-review` supplies all the information and invokes `code2b-report`, which writes the one entry of the ticket as its own entry file in `docs/history/code-changes/`. A full-success local review does not write it. A new entry has 10 fields: Who, What, Ticket, Date (the Approve time), Problems, Code smells, Low-risk, High-risk, Docs (the `docs/` paths the ticket added, modified or deleted, without the logs and handoff files) and Polish. Old entries have 9 fields (no Docs) and stay valid. Every new entry carries `- **Polish:** None`; only `code2b-polish`, through `code2b-report`, changes that field later. While the ticket's entry file is not on the default branch, a later Approve rewrites that file in place, keeping its name (a changed head needs a new final review and Approve); once it is on the default branch it is never changed again. Approve is the only automatic trigger (a hardener run alone never triggers it, and a ticketless release or polish review gets no ticket-scoped entry); the minor-finding triage mode of `code2b-code-review` never triggers it. The manual `code-changes` report through `code2b-report` is a fallback only for an approved head that has no entry; then the developer is always interviewed for the low-risk/high-risk section. Old entries may contain `Correction of` entries; no new ones are written. The implementation skill (`code2b-implement`) reports nothing. The entry fields, format and file rules are defined in `code2b-report`.

### Implementation handoff file

`code2b-implement` keeps one git-ignored handoff file per ticket, `docs/<ticket-id>_implement_handoff.md` (for example `docs/cod-868_implement_handoff.md`), whose first line is the ticket ID, and appends an entry after any implementation work (format and index rules in `code2b-implement`). It is workflow state, not a report or log, so it is written directly, not through `code2b-report`. Low-risk and high-risk items carry indexes `{1: description}` per ticket and category, starting at `1` for a new ticket; the index identifies a record and takes precedence, but descriptions are always read to detect a task already recorded. `code2b-code-review` reads the file for the final review, and `code2b-report` reads it for the change-log entry.

Cleanup happens in `code2b-implement`: when it starts work on a ticket and finds a handoff file of another ticket, it deletes that file automatically if all its items are already in an entry of `docs/history/code-changes/` (a ticket is logged only after Approve in its final human review; the handoff file stays the source until then); otherwise it shows the unlogged items and deletes the file only after the developer agrees.

### PR findings mode

CodeRabbit findings on an existing PR are processed in a separate mode coordinated by `code2b-ticket-review`: minor, trivial and info findings are triaged by `code2b-code-review` (read-only), critical and major findings are automatically `elevated` and handled with the developer, missing or unrecognized severities wait for a developer decision, approved fixes are executed by `code2b-implement`, and the user-invoked final review of `code2b-code-review` reviews the complete ticket diff from the original ticket base. In this mode the number of `elevated`/`unknown` findings never blocks or splits the ticket; unclear parts wait locally. The coordinator of `code2b-code-review` starts this mode after CodeRabbit finished, or the developer starts it by hand. The findings come through the CodeRabbit MCP integration when it is set up, otherwise the developer pastes CodeRabbit's "Prompt for AI agents" or the findings. After the last fix the coordinator asks before it starts the new final review. The developer pushes, PRBot opens the PR when the coordinator asks it in Slack, and the developer merges.

### Final human review

After CodeRabbit completes a review of the pushed ticket head with zero findings (the `code2b-code-review` coordinator watches the check and reads the result through CodeRabbit MCP, or the developer confirms it), `code2b-code-review` invokes `code2b-visualize`. It shows the complete ticket diff and before/after dependency diagrams in VS Code; Approve unlocks once every elevated block (one per High-risk item, located by its `reference`) has been opened. Optional comments on new or modified lines are summarized with `i-have-adhd`, written by `code2b-report` as entry files in `docs/retrospective/human-review-comments/` (summaries and metadata only), and committed and pushed by the coordinator together with the ticket's change-log entry (the entry alone when there are no comments) and the ticket's other pending logs. The result is "Ready to merge"; the developer merges. The log feeds a verified lead's later, explicitly started `code2b-polish` run; comments never change code, standards, ADRs, the glossary or skills automatically.

**Identity.** When an AI report or entry needs a person's identity and it is not explicitly known, ask for it. If the user declines, record the exact marker `nepoznat (pitan)` ("unknown, asked"). Do not infer identity from a local account or Git configuration, and do not claim that the user was asked when they were not.

### Lead identity

The CLAUDE.md workflow section records one or more lead developers. Each lead has a `Lead developer:` line with the name, followed by one verified identity line: the provider, the user ID, a readable name or email, and the workspace when the ID needs it (Step 7). A project with one lead keeps its two lines as they are. `code2b-polish` checks the authenticated user against these records and the company rule owners before it proposes or writes anything; `code2b-tickets` does the same to decide who may change a rule or rewrite a ticket.

- **Company rule owners.** The Code2b founders are authorized in every project, in addition to its leads. They are listed once, in this skill's [references/company-rule-owners.md](references/company-rule-owners.md), with their Linear user IDs and the Code2b workspace; never in a project. That file changes only through this skills repository's reviewed process, never from a workflow run. An owner is verified only through their own connection, like a lead ("Own connection only" below). Verify an owner as that file says: the Linear authenticated-user operation must return a listed user ID in the Code2b workspace. A Linear connector in another workspace cannot verify an owner: report it. Slack never verifies an owner. Other skills read the file from the `code2b-setup-project` skill directory, installed next to theirs; when it cannot be read, nobody is verified as an owner: say so.
- **Verified lead.** The user that a connection configured in Claude Code (never a claude.ai connector) is authenticated as in this session, when that user matches a recorded `Lead identity:` line or is a company rule owner. Every skill uses "verified lead" in this sense: whatever a verified lead may do, a verified company rule owner may do too. A name, a name-only record or an unverified identity line authorizes nobody.
- **Primary lead.** The first recorded `Lead developer:`. Where the workflow needs one person rather than an authorization, it uses the primary lead: the assignee of a rule-conflict Research ticket, and the lead tagged in a comment (or messaged on Slack) when a blocking relation or Blocked status fails. A company rule owner is never the primary lead unless the project records them as its first lead.
- **Linear first, Slack as the fallback.** Verify and record a lead through Linear whenever the Linear MCP connection works and exposes the authenticated user. Use Slack only when Linear cannot establish it (no Linear connection, or no authenticated-user operation); say why Slack was used.
- **Workspace only where the ID needs it.** A Linear user ID is a globally unique UUID: record the workspace when the operation returns it, but the ID alone identifies the user. A Slack user ID is unique only within its workspace: a Slack identity line always records the workspace (team) ID, and without it the Slack identity is not verified.
- **Own connection only.** A lead or a company rule owner is verified only through an MCP server configured in Claude Code itself (local, project or user scope). A claude.ai connector never verifies anyone: everyone signed in to the same claude.ai account shares it. This applies in `code2b-setup-project`, `code2b-polish`, `code2b-tickets` rewrite and `code2b-tickets` rule conflicts, and to the company rule owners too.
  - **How a claude.ai connector is recognized.** `claude mcp list` lists it as `claude.ai <name>` (for example `claude.ai Linear`), and its tools are named `mcp__claude_ai_<name>__…`. A server the developer added is listed under its own name (for example `linear`), with tools named `mcp__<name>__…`.
  - **Origin unknown means unverified.** When you cannot establish whether the identity tool belongs to a claude.ai connector or to a server configured in Claude Code, identity is not established: nobody is verified. Handle it like "No authenticated-user operation" below.
  - **Help, not just refusal.** When only a claude.ai connector (or no connection) is present, say that the connector is shared and offer to set up the developer's own connection with the guided steps of Step 5 ("Configure MCP connections locally").
- **Verify, never look up.** Verification happens after the Linear or Slack MCP connection works. A lead must be the user that connection is authenticated as in this session: call the connector's authenticated-user operation (for example Linear `whoami` or `get_user` with `me`), show the result, and record its user ID (and workspace, as above) only after that lead confirms it is their account. A directory search by name or email, a statement such as "I am the lead", Git configuration and the operating-system account never verify anyone.
- **First runner.** When setup runs on a project that records no lead, the developer running it becomes the primary lead. Their name and Linear user ID come from `whoami` (or `get_user` with `me`) through the developer's own Linear connection ("Own connection only"). Show the result; the developer confirms it is their account before it is recorded. Do not ask for a lead name.
  - Exception: when the first runner is a company rule owner, they do not become the project lead. Setup asks who the lead is and records the name only ("Lead not present").
  - Without a verified own Linear connection, no lead is recorded and setup stays incomplete (Linear MCP is mandatory).
  - Additional leads are added as before, approved by a verified lead ("Changing the recorded leads").
  - A project that already records a lead is unchanged.
- **Lead not present.** When the first runner is a company rule owner, or a lead is already recorded and someone else runs setup, record the name only and state that the identity is not verified. Setup can still complete; that lead stays unauthorized until they verify it in a later setup run.
- **No authenticated-user operation.** Report that the connector cannot show who it is authenticated as, and record no ID. Do not present authentication as proof of a particular person.
- **Changing the recorded leads.** Adding, removing or replacing a lead is approved by a verified lead (a currently recorded lead or a company rule owner, verified as the authenticated user in this session). Never at the request of the person the record would then authorize, unless they already are a verified lead: someone who is not may not add themselves. The "First runner" rule is the only case in which someone is recorded without a verified lead's approval, and only on a project that records no lead. The approval records a new lead's name only; their `Lead identity:` line is added once they are verified themselves, in this or a later setup run. At least one lead stays recorded. When no verified lead can approve the change, setup leaves the record unchanged: the team changes CLAUDE.md through its normal reviewed process, and setup verifies the new record afterwards.
- **Name-only record.** A `Lead developer:` line without an identity line (a legacy record, or a lead added by approval) may be completed when the authenticated user's full name matches it exactly and that user confirms the account; the preview says it completes a name-only record.
- Each recording or change is part of the approved CLAUDE.md item (Step 7).

### Retrospective (`code2b-polish`)

- **Who starts it.** Only a verified lead (a recorded lead or a company rule owner, "Lead identity"), explicitly, when they decide it is needed; `code2b-tickets`, for a verified lead who chose to change the rule a ticket draft conflicts with, scoped to that one documentation issue; or `code2b-setup-project`, for a verified lead, scoped to the "Linear comment format" section (Step 9a). It is never a background process or an automatic step after a ticket.
- **Verified lead.** Analysis may start at once; concrete proposals and every write wait until the connector shows it is authenticated as a recorded lead or a company rule owner ("Lead identity").
- **Sources.** The entry files of `docs/retrospective/doc-issues/` and `docs/retrospective/human-review-comments/`, and the Problems and Code smells of unprocessed `docs/history/code-changes/` entries. Mutation histories are not retrospective material.
- **Method.** Matt Pocock's `retro`, read from its installed instructions (it is user-invoked) and applied unmodified; Code2B's per-change approvals govern every execution.
- **Approval.** Each change is approved separately by the verified lead running the polish; there is no approve-all. COMPANY_STANDARDS stays read-only, and ADR history is preserved.
- **No universal rules.** Improvements stay in the project; polish never edits global skills. Skill complaints go to the global skill-issues channel through `code2b-report`.
- **Review and records.** `code2b-polish` starts `code2b-code-review polish` automatically (the only skill allowed to start a final review). `code2b-report` updates each processed code-changes entry's `Polish` field and removes processed retrospective entries. The run ends with one local commit, `lead-dev polished`, and prepared PR text; the verified lead pushes.

### Project log layout

`docs/history/` holds the implementation change history and the mutation histories; `docs/retrospective/` holds the documentation issues and the human-review comment summaries. Each of the five logs is a folder with one entry file per entry (Step 8a). All are version-controlled, written only through `code2b-report`, and append-only for every writer (a write is a new entry file) except `code2b-polish`'s narrow `Polish`-field updates and deletion of processed retrospective entry files. One file per entry, so merges never conflict on new entries. Who commits them: shared contract item 12. Older layouts (`docs/log/`, `docs/logs/comments.md`, the five single-file logs, a documentation-issues Canvas) are migrated by Step 8a.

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
