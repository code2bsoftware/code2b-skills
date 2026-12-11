---
name: code2b-announce
description: Turn a release note that code2b-example drafted and the developer approved into a Slack announcement draft. Use when the developer asks to announce an approved release note. Shows the draft and posts nothing.
---

# code2b-announce

Prepare the Slack announcement of one approved release note. The developer posts it; this skill writes nothing to Slack, Linear or the repository.

## Step 1: Input

Start only from a release note of code2b-example that got a clear yes to `### **Use this release note?**` in this session. Any other text: ask the developer to run code2b-example first.

## Step 2: Draft

1. First line: `:rocket: <project> release` followed by the date range from the note's title line.
2. Then one line: `Full release note: <link the developer gives>`. Never copy the note's sections or bullets.
3. Last line: `Questions: reply in this thread.`

## Step 3: Approval

Show the full draft, then ask:

```
### **Post this announcement yourself?**
```

On a clear yes, give the draft as one block for the developer to copy.
