# Split handoff

`code2b-ticket-review` hands over one ticket the developer chose to split. The original ticket keeps the first part of the work; every other part becomes a new ticket. All rules of SKILL.md and [rewrite.md](rewrite.md) apply unless this file says otherwise.

The assessment is the discovery: no mode choice, no type or area menus. The project is the ticket's own, so Step 2 asks nothing.

## 1. First check, before any drafting

Read the ticket (rewrite.md section 1), then apply the status gate and the rights of rewrite.md sections 2 and 3: Backlog, Todo or Blocked; the creator, the assignee or a verified lead. When one fails, return the exact reason to `code2b-ticket-review` and stop: no grilling, no draft, no write. Section 4 of rewrite.md ("Does it already meet the standard?") does not apply.

## 2. Split

1. The original ticket keeps the **first part** of the work, normally what the other parts depend on. Each other part becomes one new ticket. Prefer vertical slices (SKILL.md Step 5) with at most two `elevated` tasks each.
2. **No requirement is lost or duplicated.** Show a short table: **Original requirement · Ticket**. Every requirement and acceptance criterion of the original stands in exactly one row and one ticket.
3. Grill only what is missing. Keep what the ticket already states correctly.
4. Run the docs gate and the dependency scan (SKILL.md Step 6) on all drafts, the rewritten original included. A new ticket that needs the first part is blocked by the original ticket: source `dependency-scan` with the original's identifier (it is an unfinished ticket of the project).

## 3. Preview and approvals

1. Show the requirement table and the preview of the new tickets (SKILL.md Step 7), then ask priority and assignee for the new tickets only (Steps 8 and 9). The original keeps its own.
2. Show the full new title and description of the original, with its three lines of difference (rewrite.md section 7).
3. Ask both approvals **before any write**, one after the other: `### **Create these N tickets in Linear?**`, then `### **Rewrite <ID> in Linear?**`. N counts the new tickets only. Anything other than a clear yes to either one writes nothing at all.

## 4. Write order

1. The ticket-creation request for the new tickets (SKILL.md Step 11), with `entry` `standalone`: the request format has no value of its own for a split.
2. Only when every new ticket is confirmed created: the ticket-rewrite request for the original (rewrite.md section 8), as a second, separate `code2b-report` call.

When a new ticket is not confirmed created, send no rewrite: the original stays unchanged, so no requirement disappears. Report the partial result as in SKILL.md Step 11 and say that the original was not rewritten.

Return to `code2b-ticket-review`: the links of the new tickets, the link of the original, the requirement table, and which tickets to assess next (the original first).
