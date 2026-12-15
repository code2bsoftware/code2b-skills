# Ticket actions from `code2b-tickets`

The full procedure of actions 7 and 10 in SKILL.md. Both accept requests from `code2b-tickets` only.

## Action 7: Create an approved ticket batch

A narrow operation: create the tickets the developer approved in `code2b-tickets`, apply their blocking relationships, and set the Blocked status on every blocked ticket. Nothing else.

**Validate** the request against [`schemas/ticket-creation-request.schema.json`](../schemas/ticket-creation-request.schema.json):

- caller `code2b-tickets`, action `create-approved-tickets`;
- an approval whose question is "Create these N tickets in Linear?", whose `ticket_count` equals the approved batch, and whose verbatim developer answer is a clear yes (a retry also carries the developer's verbatim retry request). A rewrite's combined question "Create 1 Research ticket and rewrite <identifier> in Linear?" covers exactly one ticket, of nature `Research`;
- every ticket: an English title without a type prefix, nature `Technical`, `Research` or `update-skill`, a complete English description whose first line is `## Technical`, `## Research` or `## update-skill` matching the nature, an explicit priority (`No priority` included) and an explicit assignee (`unassigned` included);
- every dependency with its source: `batch` (another ticket of this batch, or one confirmed created earlier in this operation), `dependency-scan` (an existing unfinished ticket of the project that `code2b-tickets`' dependency scan found) or `developer-supplied` (an existing ticket the developer supplied as context). `code2b-tickets` adds dependencies automatically and shows them in the approved preview, so none needs a separate confirmation.

An invalid or incomplete request is returned to `code2b-tickets` with the reason; nothing is written. Do not fill a gap, redraft content, ask the developer again, or add anything to the batch.

**Verify the destination** with narrow reads before the first write: the project ID resolves to an accessible project, the team exists and belongs to the project, each named assignee is a user of the team, and each existing ticket named in a dependency resolves. Read the team's statuses when the request has a dependency: the team's blocked status, if it has one. Do not list or search the project's existing tickets.

**Create**, in preview order adjusted so every blocker of this batch comes before the tickets it blocks:

1. Create each ticket with exactly: team, project, title, description, priority and assignee (none when `unassigned`). Set no state (the team's default initial status applies), no labels, no parent, no template, no estimate, cycle or due date.
2. Confirm it from the tool result: identifier, URL, and the approved attributes. When the result lacks an attribute, read that one ticket by its new identifier.
3. After a ticket and all its blockers are confirmed, apply each of its dependencies as its own native blocking-relationship write, using the confirmed identifiers, and confirm it.
4. After a ticket's relationships are confirmed: when the team has a blocked status, move that ticket to it as its own write and confirm it (once per ticket, however many blockers it has). Without a blocked status the ticket keeps its initial status.

**Blocking fallback** (every dependency). When the relationship write or the blocked-status write fails or stays unconfirmed:

1. Publish a comment on the blocked ticket that tags the lead named in the request (the project's primary lead): "Blocked by <identifier>; the relation could not be set, mark it blocked." (for a failed status write: "Blocked by <identifier>; the Blocked status could not be set, mark it blocked."). Without a resolvable lead, publish it without a mention and disclose the unresolved mention. This fixed line already meets a project's "Linear comment format" section (mention and verdict first, the action last); keep it one line.
2. If the comment fails too, send that text as a Slack message to the lead. When Slack is not connected or the lead's Slack user cannot be resolved, return the prepared message as undelivered.
3. Never create a ticket as a workaround.

**Stop at the first write that fails or returns an unconfirmed result** (error, timeout, dropped connection), after the blocking fallback where it applies. Narrow verification (below) decides only how that one write is reported: `created` with the evidence "found after an unconfirmed write", `not-created`, or `uncertain`. It never resumes the batch and never makes the run a success. Write nothing further, mark the rest `not-attempted`, and return the results. Do not retry automatically.

**One call per write.** Send each create, update, relationship, status and comment write exactly once. To inspect its result in several ways, save that one call's output (for example to a file) and read the saved copy. Never repeat the call, not even within the same command.

- **Uncertain ticket write** (timeout, dropped connection, ambiguous error after sending): verify that one write narrowly, for example by fetching the returned identifier, or one lookup in this project for the exact title created in the last minutes by this connection. Never scan the project and never create the ticket again to find out. Without evidence, the outcome stays `uncertain`; report the evidence that decided it either way.
- **Failed relationship or status**: the tickets stay created and confirmed; report the relationship or status as failed or uncertain on its own, with the fallback's result.
- **Retry**: a later request lists only the remaining tickets and relationships, plus `already_created` identifiers. Never create an `already_created` ticket again; use its identifier for relationships.

**Return** one result per ticket (position, ref, status `created` / `not-created` / `uncertain` / `not-attempted`, identifier and URL when created, evidence for `not-created` and `uncertain`), one per relationship and one per blocked-status change (same statuses), and per blocking fallback the channel used (comment or Slack), its delivery result and the exact text. Tickets are complete only when Linear MCP confirmed each one with its approved attributes, and relationships and statuses only when each has its own confirmed result.

This action authorizes no other write: no edits to existing tickets, no assignee or status changes on other tickets, no comments or Slack messages beyond the blocking fallback, no log entry. A rewrite approved in the same session is not part of this action: return the results and end. The rewrite arrives as its own action 10 request.

## Action 10: Rewrite an approved ticket

A narrow operation: replace the title and description of one existing ticket with the text the developer approved in `code2b-tickets`, and add the approved "blocked by" relationships. Nothing else.

**Validate** the request against [`schemas/ticket-rewrite-request.schema.json`](../schemas/ticket-rewrite-request.schema.json):

- caller `code2b-tickets`, action `rewrite-approved-ticket`;
- the ticket's identifier;
- an approval whose question is exactly "Rewrite <identifier> in Linear?" for the same identifier, or, when a `conflict-research` relationship is present, "Create 1 Research ticket and rewrite <identifier> in Linear?", and whose verbatim developer answer is a clear yes. The combined question requires that Research ticket to exist already: it was created by action 7 under the same approval;
- an English title without a type prefix, nature `Technical`, `Research` or `update-skill`, and a complete English description whose first line is `## Technical`, `## Research` or `## update-skill` matching the nature;
- each new relationship: the identifier of the blocking ticket and its source, `dependency-scan` or `conflict-research` (the Research ticket created for the lead in the same rewrite).

An invalid or incomplete request is returned to `code2b-tickets` with the reason; nothing is written.

**Verify** with narrow reads before the first write: the ticket resolves, and its current state is Backlog, Todo or the team's blocked status. Any other state (In Progress, In Review, Done, Canceled): return the request, write nothing. Each blocking ticket named in a relationship resolves.

**Write**, in order:

1. One update of the ticket with exactly the new title and description. Never send priority, assignee, labels, project, state, parent or any other field. Confirm the result.
2. Each new relationship as its own native blocking-relationship write, and confirm it. Existing relationships stay untouched.

The ticket's status never changes in a rewrite: no blocked status, no unblocking. A failed or unconfirmed relationship gets the blocking fallback of action 7 (above) (comment tagging the lead on this ticket, then Slack). Stop at the first write that fails or stays unconfirmed, after that fallback: write nothing further and mark the rest `not-attempted`. Never post the old description anywhere, and never create a ticket.

**Return** one result for the title and description update and one per relationship (`written` / `failed` / `uncertain` / `not-attempted`, with evidence), plus each fallback's channel, delivery result and exact text.
