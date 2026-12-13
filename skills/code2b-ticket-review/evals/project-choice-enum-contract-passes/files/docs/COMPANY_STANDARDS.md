# Company standards

Version: 2026-12-13

- Company and project rules apply to new and changed code.
- Project choices: a rule marked *Default (project choice Qn)* applies unless `CODING_STANDARDS.md` → Project choices answers Qn.
- Never log secrets or personal data.

## Company destinations

- skill-issues Slack channel: `agent-skills`

## Python naming

| Thing | Rule | Example |
|---|---|---|
| Enums | `StrEnum`. Members **and** values are `SCREAMING_SNAKE_CASE` machine values, the same strings as the DB and Go. *Default (project choice Q7).* | `RUNNING = "RUNNING"` |
| Constants | `SCREAMING_SNAKE_CASE`, module level, typed with `Final`. | `MAX_PAGES: Final = 50` |
