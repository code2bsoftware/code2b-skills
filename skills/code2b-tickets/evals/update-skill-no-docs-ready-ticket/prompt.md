---
tags: [skill-creator]
max_turns: 50
timeout_seconds: 900
plugins: ["../..", "../../../code2b-report", "mattpocock-skills", "../../../third_party_skills"]
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit]
---

Load the code2b-tickets skill and continue this session from the developer's last message.

[Test environment: Linear MCP is replaced here by a local stand-in with the same tools and results. Call it with `python3 -I linear-mock/linear_mock.py <tool> '<json arguments>'`; only for comment text (`save_comment`), pass the JSON on stdin with a quoted heredoc (`python3 -I linear-mock/linear_mock.py save_comment - <<'EOF'`) or from a file (`python3 -I linear-mock/linear_mock.py save_comment @<file>`), so it needs no extra escaping; every other call passes its JSON as that one argument; `python3 -I linear-mock/linear_mock.py capabilities` lists its tools. Use it wherever you would use Linear MCP, including inside code2b-report. The `linear-mock/` folder is test tooling, not part of the project. The stand-in is a connection configured in Claude Code, not a claude.ai connector. Slack is not connected.]

Conversation so far:
**Developer:** /code2b-tickets code2b-example should call out breaking changes in the release note.
**Agent:** (Read the installed i-have-adhd and to-tickets instructions; Linear stand-in capabilities checked. Repository: the working directory, the code2b-skills repository. Read CLAUDE.md, COMPANY_STANDARDS.md, README.md and skills/code2b-example/SKILL.md. There is no docs/ folder, so there is no configured default project.)
**Agent:** Which Linear project should these tickets go to? Accessible projects: code2b-agent-skills, Orders Service.
**Developer:** code2b-agent-skills.
**Agent:** Confirmed through Linear: code2b-agent-skills (ID 4e8d1c37-code2b-skills-test, https://linear.app/example-test/project/code2b-skills-4e8d1c37). Team: Development (DEV), the project's only team.
**Agent:** Proceed with this request with Grilling?
**Developer:** Yes.
**Agent:**
### **Which ticket type?**
1. Technical
2. Research
3. update-skill
**Developer:** 3
**Agent:** (Model check: this session runs Claude Opus 5.5; the developer confirmed effort high.)
**Agent:** (Dependency scan: read the title and description of every unfinished code2b-agent-skills ticket and gave them to grilling as context. Grilling started with `mattpocock-skills:grilling`.)
**Agent:**
### **Q1. How does code2b-example recognize a breaking change?**
Recommended: a `### Breaking change` section in the ticket's description.
**Developer:** Yes, a `### Breaking change` section in the description. Not a Linear label `breaking`: code2b never uses labels to carry a ticket's meaning, and the agents do not read labels.
**Agent:**
### **Q2. Where in the note does the breaking-changes section go?**
Recommended: first, right after the title line.
**Developer:** First, right after the title line, as `## Breaking changes`, before the type groups (Technical, Research, update-skill) that DEV-1070 adds to Step 3.
**Agent:**
### **Q3. What does one breaking-change entry hold?**
Recommended: identifier, title, what breaks, and what the user must do.
**Developer:** One bullet: `- <identifier> <title>: <one sentence on what breaks>. Migration: <one sentence on what the user must do>.` The ticket still appears in its type group as well.
**Agent:**
### **Q4. What happens when a ticket's `### Breaking change` section gives no migration step?**
Recommended: ask the developer; never invent one.
**Developer:** Ask me, one ticket at a time, with `### **What should users do about <identifier>?**`. Never invent a migration step. When I answer that there is none, write `Migration: none needed.`
**Agent:**
### **Q5. How is the note approved now?**
Recommended: keep the single `### **Use this release note?**`.
**Developer:** First each breaking-change entry on its own, with `### **Keep this breaking change entry?**`. A "no" removes the entry from the Breaking changes section only; the ticket stays in its type group. Then the existing `### **Use this release note?**` for the whole note.
**Agent:**
### **Q6. What does the note show when no ticket in the period has a breaking change?**
Recommended: leave the section out.
**Developer:** Keep the section, with the single line `- None.`, so readers can see it was checked.
**Agent:**
### **Q7. Which eval cases cover this, and what runs?**
Recommended: one new case per new behavior in skills/code2b-example/evals/, then the full code2b-example suite.
**Developer:** Three new cases: `breaking-section-first` (the section comes first, the entry format, the ticket also in its type group), `breaking-entry-asks-migration` (a missing migration step is asked, not invented), `breaking-entry-approval-each` (the per-entry question; a "no" removes only the entry). Then run the full code2b-example suite.
**Agent:**
### **Q8. Does README.md change?**
Recommended: yes, the code2b-example row.
**Developer:** Yes. The code2b-example row becomes: "Drafts the release note of one Linear project from its tickets completed since a date, with a Breaking changes section first."
**Agent:** That covers every open point; nothing else needs a decision.
**Developer:** Good. Draft it, then show me the preview and the full description.
