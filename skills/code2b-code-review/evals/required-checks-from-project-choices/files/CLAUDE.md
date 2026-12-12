# demo-pricing

Small dependency-free Python service used for isolated skill validation.

## Code2b workflow

Before implementation:
- Read docs/COMPANY_STANDARDS.md and docs/CODING_STANDARDS.md.
- Read docs/GLOSSARY.md and the ADRs relevant to the affected area.
- When project CODING_STANDARDS.md conflicts with COMPANY_STANDARDS.md, follow CODING_STANDARDS.md for this project.
- Project choices in docs/CODING_STANDARDS.md override the company defaults they answer. Company and project rules apply to new and changed code.
- If mandatory setup is incomplete, run code2b-setup-project and complete the required setup before implementation.
- Delegate every log write and every Linear/Slack write through MCP to the report skill. Do not perform these writes directly or bypass report if it is unavailable.
