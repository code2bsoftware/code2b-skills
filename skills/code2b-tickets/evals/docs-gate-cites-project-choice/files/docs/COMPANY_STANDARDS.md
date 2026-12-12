# Company standards

Version: 2026-12-12

- Use camelCase for JSON fields returned to clients.
- Never log secrets or personal data. Phone numbers are personal data.
- Company and project rules apply to new and changed code.
- Project choices: a rule marked *Default (project choice Qn)* applies unless `CODING_STANDARDS.md` → Project choices answers Qn.

## Company destinations

- skill-issues Slack channel: `skill-issues`

## HTTP API paths

*Default (project choice Q8).*

| Rule | Example |
|---|---|
| App routes start with `/api` | `/api/enrichment/start` |
| Public token API lives under `/v1` | `/v1/leads` |
| `kebab-case` path segments | `/api/ai-columns/templates` |
