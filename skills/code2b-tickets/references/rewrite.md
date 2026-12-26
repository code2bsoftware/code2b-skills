# Rewrite an existing ticket

Rewrite brings one existing ticket up to the ticket standard. Only its title and description change: priority, assignee, labels, project and status stay. The dependency scan may add "blocked by" relationships; existing relationships stay. The original text is not preserved anywhere (no comment with the old description).

All rules of SKILL.md apply unless this file says otherwise: Step 0 (required skills), Step 1 (repository context, including "without readable project docs"), the grilling rules of Step 3, Steps 4 and 5 (type, areas, format, the 700-word limit, which an update-skill ticket does not have) and Step 6 (docs gate, dependency scan, and rule conflicts as [rule-conflicts.md](rule-conflicts.md) describes). The project is the ticket's own project; Step 2 does not ask for one.

**Entry.** Only an explicit request naming the ticket ("rewrite DEV-1023"). One ticket per invocation; when several are named, process them one after another, each with its own approval. The second way a rewrite starts is the split handoff from `code2b-ticket-review` ([split.md](split.md)): the original ticket is rewritten to its first part.

## 1. Read the ticket

Through Linear MCP, read-only: title, description, state, creator, assignee, team, project, priority, labels, relationships (blocked by, blocks) and all comments.

## 2. Status gate

Allowed: **Backlog**, **Todo**, **Blocked**. Refuse In Progress, In Review, Done and Canceled, and any other state that is started, completed or canceled: "DEV-1023 is In Progress; only tickets in Backlog, Todo or Blocked can be rewritten." Stop there: no grilling, no write.

## 3. Who may rewrite

The ticket's creator, its assignee, or a verified lead (a recorded lead or a company rule owner). Find the user the connector is authenticated as (Linear `whoami`, or `get_user` with `me`) and compare its user ID with the ticket's creator and assignee, with each CLAUDE.md `Lead identity:` line and with the company rule owners ([rule-conflicts.md](rule-conflicts.md) describes the lead check). The authenticated user must come from a connection configured in Claude Code (`code2b-setup-project`, "Lead identity", "Own connection only"). A claude.ai connector, or a connection whose origin cannot be established, means the authenticated user is not established. When none matches, or the authenticated user cannot be established, refuse and stop: no grilling, no write. When the cause is a claude.ai connector or an unknown origin, say so and point to the repair path (`code2b-setup-project` Step 5, "Configure MCP connections locally"). A statement such as "I created it" never verifies anyone.

## 4. Does it already meet the standard?

The ticket meets the standard when all four hold:

1. **Format:** the description follows [ticket-format.md](ticket-format.md) for its type. A legacy `## Implement` heading does not meet it.
2. **No docs conflict:** the docs gate (SKILL.md Step 6) finds none. An update-skill ticket skips this condition: the gate checks no rules for it.
3. **Sufficient detail for its areas** (update-skill: for its Design fields and Decisions): an implementer could start without a single question back.
4. **No unreported dependency:** every dependency the scan finds is already a "blocked by" relationship.

The word count is not part of this check.

- **Meets it, developer is not a verified lead:** answer exactly "DEV-1023 already meets the ticket standard; only the lead developer can rewrite it." and stop.
- **Meets it, verified lead:** continue.
- **Does not meet it:** continue, and say in one line which of the four failed.

## 5. Type, areas and grilling

Infer the type and areas from the ticket and announce them: "DEV-1023 looks like Technical · Backend." (or "DEV-1023 looks like update-skill." for a change to the code2b skills). The developer may correct them. An update-skill rewrite needs no `docs/`, runs the scope check ([update-skill-scope.md](update-skill-scope.md)), turns every point settled in the ticket's description and comments into a `### Decisions` entry (in comment order) without asking it again, and its grilling records every question and answer for the `### Decisions` section (SKILL.md Step 3).

Grill with the ticket's title, description, comments and relationships as input. Findings from `code2b-ticket-review` comments become the first questions. Fill only what is missing; keep what the ticket already states correctly. The grilling rules of SKILL.md Step 3 apply, including "missing information keeps grilling going".

An update-skill ticket is never split for size. For a Technical ticket: when the new description would pass 700 words, propose moving part of the scope into new tickets, created through the normal flow (SKILL.md Steps 7–11); the rewritten ticket keeps the rest.

The line on which check failed (step 4) and the type announcement always reach the developer, also when grilling has no question and the next message is the approval: then they open that message.

## 6. Docs gate and dependency scan

Run SKILL.md Step 6 on the new text (for update-skill: the dependency scan only). Rule conflicts follow the options in [rule-conflicts.md](rule-conflicts.md), with one difference for a developer who is not a verified lead and chooses option B:

1. Remove the conflicting requirement from the rewritten ticket.
2. Prepare the rule-conflict Research ticket for the primary lead (Urgent, assigned to the primary lead) and record the documentation issue, as in Step 6.
3. Show the Research ticket in the approval below, after the rewritten ticket: its full title and description, Urgent, assigned to the primary lead. Priority and assignee are fixed; nothing else is asked about it.
4. The rewritten ticket becomes blocked by that Research ticket; this relationship is part of the approval below.

## 7. Approval

Show, in this order:

1. The full new title and the full new description.
2. Exactly three lines of difference against the current ticket:
   ```
   Added: <what is new, including each new "blocked by" relationship>
   Removed: <what is gone>
   Changed: <what was reworded or corrected, including the title>
   ```
   Write "nothing" on a line with no difference.
3. Exactly: `### **Rewrite DEV-1023 in Linear?**`. With a rule-conflict Research ticket (step 6), show it after the three lines and ask exactly `### **Create 1 Research ticket and rewrite DEV-1023 in Linear?**` instead: one approval covers both.

A material change after approval (title, description, relationships) needs the question again. No answer, or anything other than a clear yes, writes nothing.

## 8. Write through `code2b-report`

After a clear yes to the combined question, first create the Research ticket: call `code2b-report` (SKILL.md, "Calls to other code2b skills") with a ticket-creation request (SKILL.md Step 11) for that one ticket, with the combined question and the developer's answer as its approval and `ticket_count` 1. Continue only when it is confirmed created; otherwise report as in SKILL.md Step 11 and send no rewrite. Then make a second, separate Agent call for `code2b-report` with the ticket-rewrite request below. It carries the created identifier in its `conflict-research` relationship and the same approval. The creation call authorizes no edit of the rewritten ticket's text: never write the rewrite from inside it, even when the Linear tool and the payload are at hand.

After a clear yes (or once the Research ticket exists), call `code2b-report` the same way with a ticket-rewrite request that matches `schemas/ticket-rewrite-request.schema.json` in the `code2b-report` skill directory (read it first; action `rewrite-approved-ticket`, caller `code2b-tickets`): the ticket's identifier, the new title and description, its type, the new "blocked by" relationships with their source (`dependency-scan`, or `conflict-research` for the Research ticket of step 6), the primary lead from CLAUDE.md for the blocking fallback, and the approval (the question asked and the developer's verbatim answer). `code2b-report` runs its action 10.

**Success** (title, description and every new relationship confirmed, and no write returned an error or an unconfirmed result, even when a later read found it): your entire reply is the ticket link (with a Research ticket, its link on the line before) and, on the next line, "Re-run code2b-ticket-review DEV-1023 before moving it." (omit that line for an update-skill ticket: it never goes through ticket review). The status stays as it was: a rewrite never unblocks a ticket.

**Anything else:** state the problem in one line, then what was written, what failed or is unconfirmed, and what was not attempted. For a failed relationship, say whether the lead was told (comment or Slack) and quote what was sent. Do not retry automatically.

Then continue with the next named ticket, if any.
