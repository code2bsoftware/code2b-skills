---
name: code2b-example
description: Draft the release note of one Linear project from its tickets completed since a date the developer gives. Use when the developer asks for a release note ("write the release note for Orders Service since 1 December"). Shows the draft for approval and writes nothing anywhere.
---

# code2b-example

Draft a release note for one Linear project. The developer copies the approved note wherever it belongs; this skill writes nothing to Linear, Slack or the repository.

## Step 1: Project and date

1. Ask for the Linear project and the start date when the request does not name them.
2. Confirm the project through Linear MCP (name, ID, URL).

## Step 2: Read the tickets

List the project's tickets in a completed state whose completion date is on or after the start date. Read each ticket's title and description. Ignore canceled tickets.

## Step 3: Draft

Write the note in English:

```markdown
# Release note: <project>, since <date>

- <ticket identifier> <title>: <one sentence on what changed for the user>
```

One bullet per ticket, ordered by completion date, oldest first.

## Step 4: Approval

Show the full draft, then ask:

```
### **Use this release note?**
```

On a clear yes, give the final note as one Markdown block for the developer to copy. On anything else, revise the draft with the developer and ask again.
